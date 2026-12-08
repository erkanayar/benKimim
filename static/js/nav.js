// Navbar account menu. Pages are CDN-cached and the same for everyone, so the server
// sets a "bk_member" hint cookie (no identity) and this picks the matching menu.
// Closes the <details> menus on an outside click or Escape. Without JS they still open
// and close, showing the guest menu (login redirects a member to their account).
(() => {
  const menus = document.querySelectorAll("[data-nav-menu]");
  if (!menus.length) return;
  if (document.cookie.split("; ").includes("bk_member=1")) {
    menus.forEach((menu) => {
      menu.querySelector("[data-nav-guest]")?.setAttribute("hidden", "");
      menu.querySelector("[data-nav-member]")?.removeAttribute("hidden");
    });
  }
  document.addEventListener("click", (event) => {
    menus.forEach((menu) => {
      if (menu.open && !menu.contains(event.target)) menu.open = false;
    });
  });
  // Logout asks in a pop-up instead of a separate page. Without <dialog> support the
  // link opens the /cikis/ confirm page as before.
  const dialog = document.querySelector("[data-logout-dialog]");
  if (dialog && typeof dialog.showModal === "function") {
    let logoutUrl = "";
    document.querySelectorAll("[data-logout]").forEach((link) => {
      link.addEventListener("click", (event) => {
        event.preventDefault();
        logoutUrl = link.href;
        menus.forEach((menu) => {
          menu.open = false;
        });
        dialog.showModal();
      });
    });
    dialog.querySelector("[data-logout-cancel]").addEventListener("click", () => dialog.close());
    dialog.addEventListener("click", (event) => {
      if (event.target === dialog) dialog.close(); // click on the backdrop
    });
    dialog.querySelector("[data-logout-confirm]").addEventListener("click", () => {
      const cookie = document.cookie.split("; ").find((item) => item.startsWith("csrftoken="));
      if (!cookie) {
        window.location.assign(logoutUrl); // the confirm page brings its own token
        return;
      }
      const form = document.createElement("form");
      form.method = "post";
      form.action = logoutUrl;
      const token = document.createElement("input");
      token.type = "hidden";
      token.name = "csrfmiddlewaretoken";
      token.value = decodeURIComponent(cookie.slice("csrftoken=".length));
      form.appendChild(token);
      document.body.appendChild(form);
      form.submit();
    });
  }
  document.addEventListener("keydown", (event) => {
    if (event.key !== "Escape") return;
    menus.forEach((menu) => {
      if (!menu.open) return;
      menu.open = false;
      menu.querySelector("summary").focus();
    });
  });
})();
