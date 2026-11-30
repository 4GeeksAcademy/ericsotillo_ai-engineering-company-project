/**
 * Talent form validation (spec, section 7). Messages are the briefing's, in the page language
 * (I18N-02). Timing follows "late to warn, early to reward" (VAL-12 to VAL-15):
 * - leaving a text field validates it, but only if the user typed in it (focusout);
 * - changing a select, radio or checkbox validates it (change);
 * - typing in a field that already shows an error validates it again (input).
 * Empty required fields are reported only on submission (VAL-13, VAL-16).
 */
const MESSAGES = {
  es: {
    "full-name": "El nombre debe contener al menos nombre y apellido",
    email: "Ingresa un email válido (ejemplo: nombre@empresa.com)",
    phone: "El teléfono debe incluir código de país (ejemplo: +34 612 345 678)",
    country: "Selecciona tu país de residencia",
    "years-experience": "Los años de experiencia deben estar entre 0 y 50",
    sector: "Selecciona el sector de tu interés",
    "english-level": "Indica tu nivel de inglés",
    availability: "Selecciona tu disponibilidad",
    linkedin: "Si incluyes LinkedIn, debe ser una URL válida",
    comments: (remaining) => `Los comentarios no pueden exceder 500 caracteres (quedan ${remaining})`,
    "data-policy": "Debes aceptar la política de tratamiento de datos para continuar",
    counter: (length) => (length > 500 ? `${length}/500 caracteres · sobran ${length - 500}` : `${length}/500 caracteres`),
  },
  en: {
    "full-name": "Name must contain at least first and last name",
    email: "Enter a valid email (example: name@company.com)",
    phone: "Phone must include country code (example: +34 612 345 678)",
    country: "Select your country of residence",
    "years-experience": "Years of experience must be between 0 and 50",
    sector: "Select your sector of interest",
    "english-level": "Indicate your English level",
    availability: "Select your availability",
    linkedin: "If you include LinkedIn, it must be a valid URL",
    comments: (remaining) => `Comments cannot exceed 500 characters (${remaining} remaining)`,
    "data-policy": "You must accept the data processing policy to continue",
    counter: (length) => (length > 500 ? `${length}/500 characters · ${length - 500} too many` : `${length}/500 characters`),
  },
};

const TEXT_TYPES = new Set(["text", "email", "tel", "number", "url", "textarea"]);
const CHOICE_TYPES = new Set(["select-one", "radio", "checkbox"]);

const COMMENTS_LIMIT = 500;

const messages = MESSAGES[document.documentElement.lang];
const form = document.getElementById("registro");
const counter = document.getElementById("comments-counter");
const dirty = new Set();

const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
const PHONE = /^\+\d{1,3}(?:[\s-]?\d){6,14}$/;

function value(name) {
  return form.elements[name].value.trim();
}

function check(valid, name) {
  return valid ? "" : messages[name];
}

/** Field rules (spec, section 7.2): each returns the error message, or "" when the value is valid. */
const rules = {
  "full-name": () => check(value("full-name").split(/\s+/).length >= 2, "full-name"),
  email: () => check(EMAIL.test(value("email")), "email"),
  phone: () => check(PHONE.test(value("phone")), "phone"),
  country: () => check(value("country") !== "", "country"),
  "years-experience": () => check(isYears(value("years-experience")), "years-experience"),
  sector: () => check(value("sector") !== "", "sector"),
  "english-level": () => check(value("english-level") !== "", "english-level"),
  availability: () => check(value("availability") !== "", "availability"),
  linkedin: () => check(isWebUrl(value("linkedin")), "linkedin"),
  comments: () => (commentsLength() > COMMENTS_LIMIT ? messages.comments(0) : ""),
  "data-policy": () => check(form.elements["data-policy"].checked, "data-policy"),
};

/** A whole number from 0 to 50. An empty value is not 0: Number("") would turn it into 0. */
function isYears(text) {
  const years = Number(text);
  return text !== "" && Number.isInteger(years) && years >= 0 && years <= 50;
}

/** Empty (LinkedIn is optional), or a URL that starts with http:// or https://. */
function isWebUrl(text) {
  return text === "" || ["http:", "https:"].includes(URL.parse(text)?.protocol);
}

function commentsLength() {
  return form.elements.comments.value.length;
}

/** The counter states the excess ("sobran N"); the briefing's message keeps "(quedan 0)" (plan, VAL-08). */
function updateCounter() {
  counter.textContent = messages.counter(commentsLength());
}

/** Validate one field by name, show or clear its error, and tell whether it is valid. */
export function validateField(name) {
  const message = rules[name]?.() ?? "";
  if (message) {
    showError(name, message);
  } else {
    clearError(name);
  }
  return !message;
}

function controlsOf(name) {
  return form.querySelectorAll(`[name="${name}"]`);
}

/** The block that holds the field: the radio group's fieldset, or the field's wrapper. */
function containerOf(name) {
  const control = controlsOf(name)[0];
  return control.type === "radio" ? control.closest("fieldset") : control.closest("div");
}

/** Add or remove one id in aria-describedby, keeping the others (such as a format hint). */
function setDescribedBy(control, id, present) {
  const ids = new Set(control.getAttribute("aria-describedby")?.split(" ").filter(Boolean));
  if (present) {
    ids.add(id);
  } else {
    ids.delete(id);
  }
  if (ids.size) {
    control.setAttribute("aria-describedby", [...ids].join(" "));
  } else {
    control.removeAttribute("aria-describedby");
  }
}

/** Show the message under the field and mark its controls as invalid (VAL-10). */
export function showError(name, message) {
  const id = `${name}-error`;
  let error = document.getElementById(id);
  if (!error) {
    error = document.createElement("p");
    error.id = id;
    error.className = "field-error";
    containerOf(name).append(error);
  }
  error.textContent = message;
  for (const control of controlsOf(name)) {
    control.setAttribute("aria-invalid", "true");
    setDescribedBy(control, id, true);
  }
}

/** Remove the message and the invalid state (VAL-10). */
export function clearError(name) {
  const id = `${name}-error`;
  document.getElementById(id)?.remove();
  for (const control of controlsOf(name)) {
    control.removeAttribute("aria-invalid");
    setDescribedBy(control, id, false);
  }
}

/** Field names in page order, each once (the four radios share one name). */
function fieldNames() {
  return [...new Set([...form.elements].map((control) => control.name).filter(Boolean))];
}

/** Bring the field's block into view below the sticky header, label included, and focus it. */
function focusField(name) {
  containerOf(name).scrollIntoView({ block: "start" });
  controlsOf(name)[0].focus({ preventScroll: true });
}

/** Replace the form with the success message and move focus to its heading (FRM-08). */
function showSuccess() {
  form.hidden = true;
  document.getElementById("registro-exito").hidden = false;
  document.getElementById("exito-titulo").focus();
}

// With JavaScript, the briefing's messages replace the browser's own (FRM-10 keeps them without it),
// and the counter replaces the HTML character limit.
form.noValidate = true;
form.elements.comments.removeAttribute("maxlength");
updateCounter();

form.addEventListener("input", ({ target }) => {
  dirty.add(target.name);
  if (target.name === "comments") {
    updateCounter();
    validateField("comments");
  } else if (target.getAttribute("aria-invalid") === "true") {
    validateField(target.name);
  }
});

form.addEventListener("focusout", ({ target }) => {
  if (TEXT_TYPES.has(target.type) && dirty.has(target.name)) validateField(target.name);
});

form.addEventListener("change", ({ target }) => {
  if (CHOICE_TYPES.has(target.type)) validateField(target.name);
});

/** Submission (VAL-11, VAL-16): validate every field; stop at the first error or show the success message. */
form.addEventListener("submit", (event) => {
  event.preventDefault();
  const invalid = fieldNames().filter((name) => !validateField(name));
  if (invalid.length) {
    focusField(invalid[0]);
  } else {
    showSuccess();
  }
});

/**
 * "Limpiar" (FRM-09). The browser empties the fields right after this event, so the counter
 * uses defaultValue, the value the field is about to get back.
 */
form.addEventListener("reset", () => {
  fieldNames().forEach(clearError);
  dirty.clear();
  counter.textContent = messages.counter(form.elements.comments.defaultValue.length);
  focusField("full-name");
});
