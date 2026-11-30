"""
Build the English twins (en/index.html, en/application.html) from the Spanish pages.

Each entry replaces an exact Spanish fragment with its English copy (English briefing) and states how
many times it must appear; a mismatch stops the build, so a changed Spanish text is never left untranslated.
After changing a Spanish page, update the table here, run this script, then run check_twins.py.
"""
import re
import sys
from pathlib import Path

COMMON = [
    ('<html lang="es">', '<html lang="en">', 1),
    ("Saltar al contenido", "Skip to content", 1),
    ('<span class="sr-only">Menú</span>', '<span class="sr-only">Menu</span>', 1),
    ('aria-label="Principal"', 'aria-label="Main"', 1),
    ('data-label-light="Cambiar a modo claro" data-label-dark="Cambiar a modo oscuro" aria-label="Cambiar a modo claro"',
     'data-label-light="Switch to light mode" data-label-dark="Switch to dark mode" aria-label="Switch to light mode"', 1),
    ('aria-label="Redes sociales"', 'aria-label="Social media"', 1),
    ("</span>. Todos los derechos reservados.</p>", "</span>. All rights reserved.</p>", 1),
    ('hreflang="en" lang="en" class=', 'hreflang="es" lang="es" class=', 1),
    ('EN<span class="sr-only"> – English version</span></a>', 'ES<span class="sr-only"> – Versión en español</span></a>', 1),
]

NAV = [
    ('#inicio" ', '#home" ', 1), ('>Inicio</a>', '>Home</a>', 1),
    ('#servicios" ', '#services" ', 1), ('>Servicios</a>', '>Services</a>', 1),
    ('#talento" ', '#talent" ', 1), ('>Talento</a>', '>Talent</a>', 1),
    ('#contacto" ', '#contact" ', 1), ('>Contacto</a>', '>Contact</a>', 1),
]

INDEX = COMMON + NAV + [
    ('<a href="en/" hreflang', '<a href="../" hreflang', 1),
    ("<title>Nexova | Consultora de RR. HH. y talento en Valencia y Miami</title>",
     "<title>Nexova | HR and Talent Acquisition in Valencia and Miami</title>", 1),
    ('content="Consultora de recursos humanos y adquisición de talento en Valencia y Miami: headhunting ejecutivo, outsourcing de atención al cliente y formación corporativa."',
     'content="Human resources and talent acquisition consultancy in Valencia and Miami: executive headhunting, customer support outsourcing and corporate training programs."', 1),
    ('"description": "Consultora de recursos humanos y adquisición de talento"',
     '"description": "Human resources consulting and talent acquisition"', 1),
    ('<section id="inicio" ', '<section id="home" ', 1),
    ('<section id="servicios" ', '<section id="services" ', 1),
    ('<section id="talento" ', '<section id="talent" ', 1),
    ('<section id="contacto" ', '<section id="contact" ', 1),
    ("Valencia · Miami · desde 2011", "Valencia · Miami · since 2011", 1),
    ('Construimos equipos <em class="font-accent font-normal text-gradient">excepcionales</em> para empresas en crecimiento',
     'We build <em class="font-accent font-normal text-gradient">exceptional</em> teams for growing companies', 1),
    ("Consultora de recursos humanos y adquisición de talento con más de 10 años ayudando a empresas de tecnología, retail y servicios financieros a encontrar y desarrollar el mejor talento.",
     "Human resources consulting and talent acquisition firm with over 10 years helping technology, retail, and financial services companies find and develop the best talent.", 1),
    ("Únete a nuestro banco de talento", "Join our talent pool", 2),
    (">Servicios</h2>", ">Services</h2>", 1),
    ('alt="Consultor revisando documentos con un equipo de trabajo"', 'alt="Consultant reviewing documents with a work team"', 1),
    (">Headhunting Ejecutivo</h3>", ">Executive Headhunting</h3>", 1),
    ("<li>Búsqueda y selección de perfiles ejecutivos y mandos medios</li>", "<li>Search and selection of executive and mid-management profiles</li>", 1),
    ("<li>Proceso personalizado con garantía de reemplazo</li>", "<li>Personalized process with replacement guarantee</li>", 1),
    (">Outsourcing de Atención al Cliente</h3>", ">Customer Support Outsourcing</h3>", 1),
    ("<li>Equipos especializados para empresas tecnológicas</li>", "<li>Specialized teams for technology companies</li>", 1),
    ("<li>Formación continua y supervisión dedicada</li>", "<li>Continuous training and dedicated supervision</li>", 1),
    (">Formación Corporativa</h3>", ">Corporate Training</h3>", 1),
    ("<li>Programas de soft skills y liderazgo</li>", "<li>Soft skills and leadership programs</li>", 1),
    ("<li>Cursos presenciales y en línea adaptados a cada organización</li>", "<li>In-person and online courses adapted to each organization</li>", 1),
    ('>Por qué <span translate="no">Nexova</span></h2>', '>Why <span translate="no">Nexova</span></h2>', 1),
    ('<span class="text-gradient">12</span> años de experiencia</strong>', '<span class="text-gradient">12</span> years of experience</strong>', 1),
    (">en el mercado latinoamericano</span>", ">in the Latin American market</span>", 1),
    (">Presencia regional:</strong>", ">Regional presence:</strong>", 1),
    ("</svg>España</span> y <span", "</svg>Spain</span> and <span", 1),
    ("</svg>Estados Unidos</span>", "</svg>United States</span>", 1),
    ('<span class="text-gradient">+500</span> procesos exitosos</strong>', '<span class="text-gradient">+500</span> successful selection processes</strong>', 1),
    (">de selección completados</span>", ">completed</span>", 1),
    (">Especialización sectorial</strong>", ">Sector specialization</strong>", 1),
    ('>en <span class="whitespace-nowrap">', '>in <span class="whitespace-nowrap">', 1),
    ("</svg>tecnología</span>", "</svg>technology</span>", 1),
    ("</svg>retail</span> y <span", "</svg>retail</span>, and <span", 1),
    ("</svg>finanzas</span>", "</svg>finance</span>", 1),
    (">Talento</h2>", ">Talent</h2>", 1),
    ("¿Estás en búsqueda activa o pasiva de oportunidades laborales? Regístrate en nuestro banco de talento: nuestro equipo de selección revisará tu perfil y te contactaremos si encaja con alguna de nuestras oportunidades actuales o futuras.",
     "Are you actively or passively looking for job opportunities? Join our talent pool: our selection team will review your profile and contact you if it matches any of our current or future opportunities.", 1),
    ('alt="Equipo diverso conversando en una oficina con vistas a la ciudad"', 'alt="Diverse team talking in an office with a city view"', 1),
    (">Contacto</h2>", ">Contact</h2>", 1),
]

APPLICATION = COMMON + [(old.replace('#', './#', 1), new.replace('#', './#', 1), n) if old.startswith('#') else (old, new, n) for old, new, n in NAV] + [
    ('<a href="en/application.html" hreflang', '<a href="../application.html" hreflang', 1),
    ("<title>Únete al banco de talento de Nexova | Registro de candidatos</title>",
     "<title>Join the Nexova Talent Pool | Candidate Registration Form</title>", 1),
    ('content="Regístrate en el banco de talento de Nexova: déjanos tus datos, experiencia, sector de interés, nivel de inglés y disponibilidad para nuevas oportunidades."',
     'content="Join the Nexova talent pool: share your contact details, professional experience, sector of interest, English level and availability for new job opportunities."', 1),
    ('Únete a nuestro banco de <em class="font-accent font-normal text-gradient">talento</em>',
     'Join our <em class="font-accent font-normal text-gradient">talent</em> pool', 1),
    ('aria-label="Aviso para empresas"', 'aria-label="Notice for companies"', 1),
    ("¿Eres una empresa buscando talento? Escríbenos a ", "Are you a company looking for talent? Write to us at ", 1),
    ('Los campos marcados con <span class="text-accent">*</span> son obligatorios.',
     'Fields marked with <span class="text-accent">*</span> are required.', 1),
    (">Datos de contacto</legend>", ">Contact details</legend>", 1),
    (">Nombre completo <span", ">Full name <span", 1),
    (">Teléfono <span", ">Phone <span", 1),
    (">Formato: +[código país] [número] (ej: +34 612 345 678)</p>", ">Format: +[country code] [number] (e.g., +34 612 345 678)</p>", 1),
    (">País de residencia <span", ">Country of residence <span", 1),
    ('<option value="">Selecciona una opción</option>', '<option value="">Select an option</option>', 3),
    ('<option value="ES">España</option>', '<option value="ES">Spain</option>', 1),
    ('<option value="US">Estados Unidos</option>', '<option value="US">United States</option>', 1),
    ('<option value="other">Otro</option>', '<option value="other">Other</option>', 2),
    (">Experiencia profesional</legend>", ">Professional background</legend>", 1),
    (">Años de experiencia <span", ">Years of experience <span", 1),
    (">Sector de interés <span", ">Sector of interest <span", 1),
    ('<option value="technology">Tecnología</option>', '<option value="technology">Technology</option>', 1),
    ('<option value="financial-services">Servicios Financieros</option>', '<option value="financial-services">Financial Services</option>', 1),
    ('<option value="consulting">Consultoría</option>', '<option value="consulting">Consulting</option>', 1),
    (">Nivel de inglés <span", ">English level <span", 1),
    ('<option value="basic">Básico</option>', '<option value="basic">Basic</option>', 1),
    ('<option value="intermediate">Intermedio</option>', '<option value="intermediate">Intermediate</option>', 1),
    ('<option value="advanced">Avanzado</option>', '<option value="advanced">Advanced</option>', 1),
    ('<option value="native">Nativo</option>', '<option value="native">Native</option>', 1),
    (">Disponibilidad <span", ">Availability <span", 1),
    ("                  Inmediata\n", "                  Immediate\n", 1),
    ("                  1 mes\n", "                  1 month\n", 1),
    ("                  2-3 meses\n", "                  2-3 months\n", 1),
    ("                  Solo explorando\n", "                  Just exploring\n", 1),
    (">LinkedIn (URL del perfil) <span", ">LinkedIn (profile URL) <span", 1),
    (">(opcional)</span>", ">(optional)</span>", 2),
    (">Empieza por https:// (ej: https://www.linkedin.com/in/tu-perfil)</p>", ">Starts with https:// (e.g., https://www.linkedin.com/in/your-profile)</p>", 1),
    (">Comentarios y política de datos</legend>", ">Comments and data policy</legend>", 1),
    (">Comentarios adicionales <span", ">Additional comments <span", 1),
    (">Máximo 500 caracteres</p>", ">Maximum 500 characters</p>", 1),
    (">Acepto política de datos <span", ">I accept the data policy <span", 1),
    (">Enviar</button>", ">Send</button>", 1),
    (">Limpiar</button>", ">Clear</button>", 1),
    ('>¡Gracias por tu interés en <span translate="no">Nexova</span>!</h2>', '>Thank you for your interest in <span translate="no">Nexova</span>!</h2>', 1),
    ("Hemos recibido tu información. Nuestro equipo de selección la revisará y te contactaremos en caso de que tu perfil encaje con alguna de nuestras oportunidades actuales o futuras.",
     "We have received your information. Our selection team will review it and contact you if your profile matches any of our current or future opportunities.", 1),
    ("Mientras tanto, síguenos en <a", "In the meantime, follow us on <a", 1),
    ("</a> para estar al día de nuestras vacantes y contenido sobre desarrollo profesional.</p>", "</a> to stay updated on our vacancies and professional development content.</p>", 1),
]

PATHS = re.compile(r'(?<=["\s,])(img|css|fonts)/|(?<=src=")(nav|theme|validation)\.js')


def build(source, replacements):
    text = Path(source).read_text(encoding="utf-8")
    for old, new, expected in replacements:
        found = text.count(old)
        if found != expected:
            sys.exit(f"{source}: expected {expected}x, found {found}x: {old[:70]!r}")
        text = text.replace(old, new)
    return PATHS.sub(lambda m: "../" + m.group(0), text)


if __name__ == "__main__":
    site = Path(__file__).resolve().parent.parent
    for name, table in (("index.html", INDEX), ("application.html", APPLICATION)):
        (site / "en" / name).write_text(build(site / name, table), encoding="utf-8")
        print("written", Path("en") / name)
