/**
 * Mobile menu (LND-04 to LND-06): below the md breakpoint the main navigation collapses
 * behind the menu button. Without JavaScript the button stays hidden and the links visible.
 */
const button = document.getElementById("menu-toggle");
const menu = document.getElementById("menu-principal");

function setOpen(open) {
  button.setAttribute("aria-expanded", String(open));
  menu.dataset.collapsed = String(!open);
}

function isOpen() {
  return button.getAttribute("aria-expanded") === "true";
}

button.hidden = false;
setOpen(false);

button.addEventListener("click", () => setOpen(!isOpen()));

menu.addEventListener("click", (event) => {
  if (event.target.closest("a")) setOpen(false);
});

document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && isOpen()) {
    setOpen(false);
    button.focus();
  }
});
