/* benkimim? quiz player: turns the server-rendered form into a one-question-at-a-time flow.
 * Without JS the same form works as a single page (docs/ARCHITECTURE.md §5.4).
 * Progress is kept in localStorage per quiz version; scoring happens only on the server. */
(function () {
  "use strict";

  var form = document.querySelector("[data-quiz-form]");
  if (!form) return;

  var questions = Array.prototype.slice.call(form.querySelectorAll("[data-question]"));
  var total = questions.length;
  if (!total) return;

  var slug = form.dataset.slug;
  var version = form.dataset.version;
  var storageKey = "bk:quiz:" + slug + ":v" + version;
  var prevButton = form.querySelector("[data-prev]");
  var nextButton = form.querySelector("[data-next]");
  var submitButton = form.querySelector("[data-submit]");
  var progress = document.querySelector("[data-progress]");
  var progressBar = document.querySelector("[data-progressbar]");
  var progressFill = document.querySelector("[data-progressfill]");
  var counter = document.querySelector("[data-counter]");
  var errorBox = document.querySelector("[data-error]");
  var current = 0;
  var pointerSelect = false;
  var advanceTimer = null;
  var submitting = false;

  /* ---------- storage ---------- */
  function storage() {
    try {
      var probe = "bk:probe";
      window.localStorage.setItem(probe, "1");
      window.localStorage.removeItem(probe);
      return window.localStorage;
    } catch (e) {
      return null;
    }
  }
  var store = storage();

  function dropOtherVersions() {
    if (!store) return;
    var prefix = "bk:quiz:" + slug + ":v";
    for (var i = store.length - 1; i >= 0; i--) {
      var key = store.key(i);
      if (key && key.indexOf(prefix) === 0 && key !== storageKey) store.removeItem(key);
    }
  }

  function answers() {
    var data = {};
    questions.forEach(function (fieldset) {
      var checked = fieldset.querySelector("input[type=radio]:checked");
      if (checked) data[fieldset.dataset.question] = checked.value;
    });
    return data;
  }

  function save() {
    if (!store) return;
    try {
      store.setItem(storageKey, JSON.stringify({ answers: answers(), currentIndex: current, startedAt: Date.now() }));
    } catch (e) {
      /* storage full or blocked: the quiz still works without resume */
    }
  }

  function restore() {
    if (!store) return null;
    try {
      return JSON.parse(store.getItem(storageKey) || "null");
    } catch (e) {
      return null;
    }
  }

  function clearSaved() {
    if (store) store.removeItem(storageKey);
  }

  /* ---------- rendering ---------- */
  function isAnswered(index) {
    return !!questions[index].querySelector("input[type=radio]:checked");
  }

  function firstUnanswered() {
    for (var i = 0; i < total; i++) if (!isAnswered(i)) return i;
    return -1;
  }

  function showError(text) {
    errorBox.textContent = "";
    if (!text) return;
    var box = document.createElement("div");
    box.className = "flex items-start gap-3 rounded-2xl bg-pink-100 px-4 py-3 font-semibold text-pink-700";
    box.textContent = text;
    errorBox.appendChild(box);
  }

  function render(focus) {
    questions.forEach(function (fieldset, index) {
      fieldset.hidden = index !== current;
    });
    var last = current === total - 1;
    prevButton.classList.toggle("hidden", current === 0);
    nextButton.classList.toggle("hidden", last);
    submitButton.classList.toggle("hidden", !last);
    updateSubmit();
    var done = Object.keys(answers()).length;
    counter.textContent = form.dataset.textCounter.replace("{current}", current + 1).replace("{total}", total);
    progressBar.setAttribute("aria-valuenow", String(done));
    progressFill.style.width = (100 * done) / total + "%";
    if (focus) {
      var legend = questions[current].querySelector("legend");
      questions[current].setAttribute("tabindex", "-1");
      questions[current].focus({ preventScroll: true });
      window.scrollTo({ top: 0, behavior: "smooth" });
      if (legend) legend.scrollIntoView({ block: "nearest" });
    }
  }

  // "Show my result" stays inactive until the last question has an answer (the server
  // still checks every answer). It is also off while the answers are being sent.
  function updateSubmit() {
    var ready = !submitting && isAnswered(total - 1);
    submitButton.disabled = !ready;
    submitButton.setAttribute("aria-disabled", ready ? "false" : "true");
  }

  function go(index) {
    window.clearTimeout(advanceTimer);
    current = Math.max(0, Math.min(total - 1, index));
    save();
    render(true);
  }

  function next() {
    if (!isAnswered(current)) {
      showError(form.dataset.textUnanswered);
      return;
    }
    showError("");
    if (current < total - 1) go(current + 1);
    else submit();
  }

  /* ---------- submit ---------- */
  function submit() {
    if (submitting) return;
    var missing = firstUnanswered();
    if (missing !== -1) {
      go(missing);
      showError(form.dataset.textUnanswered);
      return;
    }
    submitting = true;
    submitButton.setAttribute("aria-busy", "true");
    updateSubmit();
    fetch(form.action, {
      method: "POST",
      body: new FormData(form),
      headers: { Accept: "application/json" },
      credentials: "same-origin",
    })
      .then(function (response) {
        return response.json().then(function (data) {
          return { ok: response.ok, data: data };
        });
      })
      .then(function (result) {
        if (result.ok && result.data.redirect) {
          clearSaved();
          window.location.assign(result.data.redirect);
          return;
        }
        fail(result.data || {});
      })
      .catch(function () {
        fail({ message: form.dataset.textNetwork });
      });
  }

  function fail(data) {
    submitting = false;
    submitButton.removeAttribute("aria-busy");
    updateSubmit();
    showError(data.message || form.dataset.textNetwork);
    if (data.error === "stale") {
      clearSaved();
      window.setTimeout(function () {
        window.location.reload();
      }, 2500);
      return;
    }
    if (data.question_id) {
      var index = questions.findIndex(function (fieldset) {
        return fieldset.dataset.question === String(data.question_id);
      });
      if (index !== -1) go(index);
    }
  }

  /* ---------- events ---------- */
  form.addEventListener("pointerdown", function (event) {
    if (event.target.closest("label")) pointerSelect = true;
  });

  form.addEventListener("change", function (event) {
    if (event.target.type !== "radio") return;
    showError("");
    save();
    render(false);
    var auto = pointerSelect;
    pointerSelect = false;
    // Arrow keys move inside the radio group without jumping ahead; taps and digits advance
    // after a short pause, so the chosen option is seen highlighted first.
    if (auto && current < total - 1) {
      window.clearTimeout(advanceTimer);
      advanceTimer = window.setTimeout(function () {
        go(current + 1);
      }, 600);
    }
  });

  prevButton.addEventListener("click", function () {
    showError("");
    go(current - 1);
  });
  nextButton.addEventListener("click", next);
  form.addEventListener("submit", function (event) {
    event.preventDefault();
    submit();
  });

  document.addEventListener("keydown", function (event) {
    if (event.altKey || event.ctrlKey || event.metaKey) return;
    var tag = (event.target.tagName || "").toLowerCase();
    if (tag === "textarea" || (tag === "input" && event.target.type !== "radio")) return;
    if (/^[1-9]$/.test(event.key)) {
      var radios = questions[current].querySelectorAll("input[type=radio]");
      var radio = radios[Number(event.key) - 1];
      if (radio) {
        event.preventDefault();
        pointerSelect = true;
        radio.checked = true;
        radio.dispatchEvent(new Event("change", { bubbles: true }));
        radio.focus({ preventScroll: true });
      }
    } else if (event.key === "Enter" && tag !== "button" && tag !== "a") {
      event.preventDefault();
      next();
    }
  });

  /* ---------- start ---------- */
  dropOtherVersions();
  var errorQuestion = form.dataset.errorQuestion;
  var saved = restore();
  if (!errorQuestion && saved && saved.answers) {
    Object.keys(saved.answers).forEach(function (questionId) {
      var radio = form.querySelector('input[name="q' + questionId + '"][value="' + String(saved.answers[questionId]).replace(/[^0-9]/g, "") + '"]');
      if (radio) radio.checked = true;
    });
    current = Math.max(0, Math.min(total - 1, Number(saved.currentIndex) || 0));
  }
  if (errorQuestion) {
    var errorIndex = questions.findIndex(function (fieldset) {
      return fieldset.dataset.question === errorQuestion;
    });
    if (errorIndex !== -1) current = errorIndex;
  }
  progress.classList.remove("hidden");
  render(false);
})();
