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
  document.addEventListener("keydown", (event) => {
    if (event.key !== "Escape") return;
    menus.forEach((menu) => {
      if (!menu.open) return;
      menu.open = false;
      menu.querySelector("summary").focus();
    });
  });
})();
