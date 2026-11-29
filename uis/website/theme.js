/**
 * Theme button (THM-02 to THM-05): switches between the dark theme (default) and the light
 * theme and remembers the choice. The inline script in <head> applies a stored choice before
 * the first paint; without JavaScript the button stays hidden and the dark theme is shown.
 * Button labels come from data attributes, so the same file serves every language.
 */
const root = document.documentElement;
const button = document.getElementById("theme-toggle");

function isLight() {
  return root.dataset.theme === "light";
}

function updateButton() {
  button.setAttribute("aria-label", isLight() ? button.dataset.labelDark : button.dataset.labelLight);
}

function saveTheme(theme) {
  try {
    localStorage.setItem("theme", theme);
  } catch {
    // Storage can be blocked (for example, strict privacy settings): the switch still works for this page.
  }
}

button.hidden = false;
updateButton();

button.addEventListener("click", () => {
  if (isLight()) {
    delete root.dataset.theme;
  } else {
    root.dataset.theme = "light";
  }
  saveTheme(isLight() ? "light" : "dark");
  updateButton();
});
