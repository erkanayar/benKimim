// Search-as-you-type for templates/components/search_form.html. While the user types,
// the top published matches appear in a panel below the box (ARIA 1.2 combobox +
// listbox). Enter on a highlighted option opens that quiz; otherwise the form submits
// to the search page, which is also what happens without JS. Text is set with
// textContent only; the labels come from data attributes (translated server-side).
(() => {
  const MIN_LENGTH = 2;
  const DELAY_MS = 250;
  const TONES = ["brand", "pink", "sky", "mint", "peach"];

  function setup(form) {
    const input = form.querySelector("[data-suggest-input]");
    const panel = form.querySelector("[data-suggest-panel]");
    const list = form.querySelector("[data-suggest-list]");
    const empty = form.querySelector("[data-suggest-empty]");
    const all = form.querySelector("[data-suggest-all]");
    const status = form.querySelector("[data-suggest-status]");
    const template = form.querySelector("[data-suggest-template]");
    if (!input || !panel || !list || !template) return;

    const cache = new Map();
    let timer = 0;
    let controller = null;
    let options = [];
    let active = -1;
    let shownQuery = "";

    input.setAttribute("role", "combobox");
    input.setAttribute("aria-autocomplete", "list");
    input.setAttribute("aria-controls", list.id);
    input.setAttribute("aria-expanded", "false");

    function open() {
      panel.hidden = false;
      input.setAttribute("aria-expanded", "true");
    }

    function close() {
      panel.hidden = true;
      input.setAttribute("aria-expanded", "false");
      setActive(-1);
    }

    function setActive(index) {
      if (options[active]) options[active].setAttribute("aria-selected", "false");
      active = index;
      const option = options[active];
      if (option) {
        option.setAttribute("aria-selected", "true");
        input.setAttribute("aria-activedescendant", option.id);
        option.scrollIntoView({ block: "nearest" });
      } else {
        input.removeAttribute("aria-activedescendant");
      }
    }

    function buildOption(item, index) {
      const option = template.content.firstElementChild.cloneNode(true);
      option.id = `${list.id}-${index}`;
      if (TONES.includes(item.color)) option.classList.add(`tone-${item.color}`);
      option.querySelector("[data-suggest-link]").href = item.url;
      option.querySelector("[data-suggest-title]").textContent = item.title;
      option.querySelector("[data-suggest-category]").textContent = item.category;
      if (item.image) {
        const img = option.querySelector("[data-suggest-img]");
        img.src = item.image;
        img.hidden = false;
        option.querySelector("[data-suggest-mark]").hidden = true;
      }
      option.addEventListener("mousedown", (event) => event.preventDefault()); // keep focus
      option.addEventListener("mousemove", () => {
        if (active !== index) setActive(index);
      });
      return option;
    }

    function render(query, results) {
      shownQuery = query;
      list.replaceChildren(...results.map(buildOption));
      options = Array.from(list.children);
      active = -1;
      input.removeAttribute("aria-activedescendant");
      const found = results.length > 0;
      list.hidden = !found;
      if (empty) empty.hidden = found;
      if (all) {
        const url = new URL(form.action, window.location.href);
        url.searchParams.set("q", query);
        all.href = url.pathname + url.search;
        all.hidden = !found;
      }
      if (status) {
        status.textContent = found
          ? (form.dataset.textFound || "{count}").replace("{count}", String(results.length))
          : form.dataset.textEmpty || "";
      }
      open();
    }

    async function load(query) {
      if (cache.has(query)) {
        render(query, cache.get(query));
        return;
      }
      if (controller) controller.abort();
      controller = new AbortController();
      const url = new URL(form.dataset.suggestUrl, window.location.href);
      url.searchParams.set("q", query);
      try {
        const response = await fetch(url, {
          signal: controller.signal,
          headers: { Accept: "application/json" },
        });
        if (!response.ok) return;
        const data = await response.json();
        const results = Array.isArray(data.results) ? data.results : [];
        cache.set(query, results);
        if (input.value.trim() === query) render(query, results);
      } catch (error) {
        if (error.name !== "AbortError") close(); // offline etc.: the form still works
      }
    }

    input.addEventListener("input", () => {
      window.clearTimeout(timer);
      const query = input.value.trim();
      if (query.length < MIN_LENGTH) {
        if (controller) controller.abort();
        close();
        if (status) status.textContent = "";
        return;
      }
      timer = window.setTimeout(() => load(query), DELAY_MS);
    });

    input.addEventListener("focus", () => {
      const query = input.value.trim();
      if (query.length >= MIN_LENGTH && query === shownQuery) open();
    });

    input.addEventListener("keydown", (event) => {
      if (event.isComposing) return;
      const count = options.length;
      switch (event.key) {
        case "ArrowDown":
          if (panel.hidden) {
            if (input.value.trim() === shownQuery && shownQuery) open();
            else return;
          }
          if (count) setActive((active + 1) % count);
          event.preventDefault();
          break;
        case "ArrowUp":
          if (panel.hidden || !count) return;
          setActive(active <= 0 ? count - 1 : active - 1);
          event.preventDefault();
          break;
        case "Enter":
          if (!panel.hidden && options[active]) {
            event.preventDefault();
            options[active].querySelector("[data-suggest-link]").click();
          }
          break; // no highlighted option: the form submits to the search page
        case "Escape":
          if (!panel.hidden) {
            event.preventDefault();
            close();
          }
          break;
        default:
      }
    });

    document.addEventListener("pointerdown", (event) => {
      if (!form.contains(event.target)) close();
    });
    form.addEventListener("focusout", (event) => {
      if (!form.contains(event.relatedTarget)) close();
    });
  }

  document.querySelectorAll("[data-search-suggest]").forEach(setup);
})();
