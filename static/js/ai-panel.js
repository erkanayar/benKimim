/* benkimim? "Sana özel yorum": asks the server once, polls while pending (max 5 × 2 s).
 * AI text is inserted with textContent only. docs/AI_INTEGRATION.md §2.2 */
(function () {
  "use strict";

  var panel = document.querySelector("[data-ai-panel]");
  if (!panel) return;
  var button = panel.querySelector("[data-ai-button]");
  if (!button) return; // comment already rendered by the server

  var intro = panel.querySelector("[data-ai-intro]");
  var loading = panel.querySelector("[data-ai-loading]");
  var status = panel.querySelector("[data-ai-status]");
  var content = panel.querySelector("[data-ai-content]");
  var token = panel.querySelector("input[name=csrfmiddlewaretoken]").value;
  var polls = 0;

  function show(el, visible) {
    el.classList.toggle("hidden", !visible);
    el.classList.toggle("flex", visible);
  }

  function fail(message, reason) {
    show(loading, false);
    status.textContent = message || panel.dataset.textError;
    button.disabled = false;
    button.removeAttribute("aria-disabled");
    // Out of quota: trying again today will not help, so the button goes away.
    if (reason === "quota") intro.classList.add("hidden");
  }

  function render(data) {
    panel.querySelector('[data-ai-field="headline"]').textContent = data.headline;
    panel.querySelector('[data-ai-field="summary"]').textContent = data.summary;
    ["strengths", "growth_areas", "tips"].forEach(function (key) {
      var list = panel.querySelector('[data-ai-field="' + key + '"]');
      list.textContent = "";
      (data[key] || []).forEach(function (item) {
        var li = document.createElement("li");
        li.textContent = item;
        list.appendChild(li);
      });
    });
    show(loading, false);
    intro.classList.add("hidden");
    show(content, true);
  }

  function request() {
    fetch(panel.dataset.url, {
      method: "POST",
      credentials: "same-origin",
      headers: { "X-CSRFToken": token, Accept: "application/json" },
    })
      .then(function (response) {
        return response.json().then(function (body) {
          return { code: response.status, body: body };
        });
      })
      .then(function (res) {
        if (res.body.status === "done") return render(res.body.content);
        if (res.body.status === "pending" && polls < 5) {
          polls += 1;
          return window.setTimeout(request, 2000);
        }
        fail(res.body.message, res.body.reason);
      })
      .catch(function () {
        fail();
      });
  }

  button.addEventListener("click", function () {
    button.disabled = true;
    button.setAttribute("aria-disabled", "true");
    status.textContent = "";
    show(loading, true);
    polls = 0;
    request();
  });
})();
