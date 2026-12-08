// Signup: "Üye ol" stays inactive until the terms box is ticked. Without JS the button
// works as before and the server still requires the box.
(() => {
  const form = document.querySelector("[data-signup-form]");
  if (!form) return;
  const box = form.querySelector('input[name="terms_accepted"]');
  const button = form.querySelector("[data-signup-submit]");
  if (!box || !button) return;
  const sync = () => {
    button.disabled = !box.checked;
    button.setAttribute("aria-disabled", box.checked ? "false" : "true");
  };
  box.addEventListener("change", sync);
  window.addEventListener("pageshow", sync); // the browser may restore the tick on Back
  sync();
})();
