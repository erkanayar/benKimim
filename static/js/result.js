/* benkimim? result sharing: Web Share, copy link and a 1080×1350 result card drawn on <canvas>.
 * The card only shows public outcome info (no answers, no personal text). docs/DESIGN_SYSTEM.md §9 */
(function () {
  "use strict";

  var panel = document.querySelector("[data-share]");
  if (!panel) return;

  var url = panel.dataset.url;
  var text = panel.dataset.text;
  var status = panel.querySelector("[data-share-status]");
  var nativeButton = panel.querySelector("[data-share-native]");
  var copyButton = panel.querySelector("[data-share-copy]");
  var cardButton = panel.querySelector("[data-share-card]");

  function say(message) {
    status.textContent = message;
  }

  if (navigator.share) {
    nativeButton.classList.remove("hidden");
    nativeButton.addEventListener("click", function () {
      navigator.share({ title: document.title, text: text, url: url }).catch(function () {
        /* user closed the share sheet */
      });
    });
  }

  if (navigator.clipboard && window.isSecureContext) {
    copyButton.classList.remove("hidden");
    copyButton.addEventListener("click", function () {
      navigator.clipboard.writeText(url).then(
        function () {
          say(panel.dataset.textCopied);
        },
        function () {
          say(panel.dataset.textCopyFailed);
        }
      );
    });
  }

  /* ---------- result card ---------- */
  var W = 1080;
  var H = 1350;

  function loadImage(src, cors) {
    return new Promise(function (resolve) {
      if (!src) return resolve(null);
      var image = new Image();
      if (cors) image.crossOrigin = "anonymous";
      image.onload = function () {
        resolve(image);
      };
      image.onerror = function () {
        resolve(null); // the card is still drawn without this image
      };
      image.src = src;
    });
  }

  function wrap(ctx, value, maxWidth, maxLines) {
    var words = String(value).split(/\s+/);
    var lines = [];
    var line = "";
    for (var i = 0; i < words.length; i++) {
      var test = line ? line + " " + words[i] : words[i];
      if (ctx.measureText(test).width > maxWidth && line) {
        lines.push(line);
        line = words[i];
        if (lines.length === maxLines) break;
      } else {
        line = test;
      }
    }
    if (lines.length < maxLines && line) lines.push(line);
    if (lines.length === maxLines && i < words.length) {
      var last = lines[maxLines - 1];
      while (ctx.measureText(last + "…").width > maxWidth && last.length) last = last.slice(0, -1);
      lines[maxLines - 1] = last.replace(/\s+$/, "") + "…";
    }
    return lines;
  }

  function roundRect(ctx, x, y, w, h, r) {
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
  }

  function drawCard(data, logo, picture) {
    var canvas = document.createElement("canvas");
    canvas.width = W;
    canvas.height = H;
    var ctx = canvas.getContext("2d");

    // Same "bold blocks" look as the site: flat sun-yellow, ink outlines, hard shadows.
    var INK = "#111111";
    var FONT = '"Bricolage Grotesque", sans-serif';
    ctx.fillStyle = "#ffd23f";
    ctx.fillRect(0, 0, W, H);

    roundRect(ctx, 86, 216, W - 160, H - 340, 40);
    ctx.fillStyle = INK;
    ctx.fill();
    roundRect(ctx, 70, 200, W - 160, H - 340, 40);
    ctx.fillStyle = "#ffffff";
    ctx.fill();
    ctx.lineWidth = 6;
    ctx.strokeStyle = INK;
    ctx.stroke();

    if (logo) ctx.drawImage(logo, (W - 376) / 2, 80, 376, 80);

    var y = 290;
    ctx.textAlign = "center";
    ctx.fillStyle = "#4a4a4a";
    ctx.font = "700 38px " + FONT;
    wrap(ctx, data.cardQuiz, W - 280, 2).forEach(function (line) {
      ctx.fillText(line, W / 2 - 10, y);
      y += 50;
    });

    var size = 340;
    var left = W / 2 - 10 - size / 2;
    var top = y + 20;
    roundRect(ctx, left + 12, top + 12, size, size, 36);
    ctx.fillStyle = INK;
    ctx.fill();
    ctx.save();
    roundRect(ctx, left, top, size, size, 36);
    ctx.clip();
    if (!picture) {
      // Same placeholder as the site's cards: a yellow block with a question mark.
      ctx.fillStyle = "#ffd23f";
      ctx.fillRect(left, top, size, size);
      ctx.fillStyle = INK;
      ctx.font = "800 220px " + FONT;
      ctx.textBaseline = "middle";
      ctx.fillText("?", W / 2 - 10, top + size / 2 + 8);
      ctx.textBaseline = "alphabetic";
    } else {
      var scale = Math.max(size / picture.width, size / picture.height);
      var w = picture.width * scale;
      var h = picture.height * scale;
      ctx.drawImage(picture, left + size / 2 - w / 2, top + size / 2 - h / 2, w, h);
    }
    ctx.restore();
    roundRect(ctx, left, top, size, size, 36);
    ctx.lineWidth = 6;
    ctx.strokeStyle = INK;
    ctx.stroke();
    y = top + size + 100;

    ctx.fillStyle = INK;
    ctx.font = "800 76px " + FONT;
    wrap(ctx, data.cardTitle, W - 280, 2).forEach(function (line) {
      ctx.fillText(line, W / 2 - 10, y);
      y += 84;
    });

    ctx.fillStyle = "#4a4a4a";
    ctx.font = "500 38px " + FONT;
    y += 6;
    wrap(ctx, data.cardText, W - 300, 3).forEach(function (line) {
      ctx.fillText(line, W / 2 - 10, y);
      y += 54;
    });

    ctx.fillStyle = INK;
    ctx.font = "800 40px " + FONT;
    ctx.fillText(data.cardSite, W / 2, H - 56);
    return canvas;
  }

  function deliver(canvas, filename) {
    return new Promise(function (resolve, reject) {
      canvas.toBlob(function (blob) {
        if (!blob) return reject(new Error("empty card"));
        var file = new File([blob], filename, { type: "image/png" });
        if (navigator.canShare && navigator.canShare({ files: [file] })) {
          navigator.share({ files: [file], text: text + " " + url }).then(resolve, resolve);
          return;
        }
        var link = document.createElement("a");
        link.href = URL.createObjectURL(blob);
        link.download = filename;
        document.body.appendChild(link);
        link.click();
        link.remove();
        window.setTimeout(function () {
          URL.revokeObjectURL(link.href);
        }, 1000);
        resolve();
      }, "image/png");
    });
  }

  if (cardButton && window.HTMLCanvasElement && HTMLCanvasElement.prototype.toBlob) {
    cardButton.classList.remove("hidden");
    cardButton.addEventListener("click", function () {
      var data = cardButton.dataset;
      cardButton.disabled = true;
      cardButton.setAttribute("aria-busy", "true");
      var fonts = document.fonts
        ? Promise.all([
            document.fonts.load("800 76px \"Bricolage Grotesque\""),
            document.fonts.load("500 38px \"Bricolage Grotesque\""),
          ]).catch(function () {})
        : Promise.resolve();
      fonts
        .then(function () {
          return Promise.all([loadImage(data.cardLogo, false), loadImage(data.cardImage, true)]);
        })
        .then(function (images) {
          return deliver(drawCard(data, images[0], images[1]), data.cardFilename);
        })
        .catch(function () {
          say(panel.dataset.textCardFailed);
        })
        .then(function () {
          cardButton.disabled = false;
          cardButton.removeAttribute("aria-busy");
        });
    });
  }
})();

/* Friend comparison invite: Web Share and copy for the invite link (apps/quizzes/compare.py). */
(function () {
  "use strict";

  var panel = document.querySelector("[data-compare]");
  if (!panel) return;

  var url = panel.dataset.url;
  var text = panel.dataset.text;
  var status = panel.querySelector("[data-compare-status]");
  var nativeButton = panel.querySelector("[data-compare-native]");
  var copyButton = panel.querySelector("[data-compare-copy]");

  if (navigator.share) {
    nativeButton.classList.remove("hidden");
    nativeButton.addEventListener("click", function () {
      navigator.share({ title: document.title, text: text, url: url }).catch(function () {
        /* user closed the share sheet */
      });
    });
  }

  if (navigator.clipboard && window.isSecureContext) {
    copyButton.classList.remove("hidden");
    copyButton.addEventListener("click", function () {
      navigator.clipboard.writeText(url).then(
        function () {
          status.textContent = panel.dataset.textCopied;
        },
        function () {
          status.textContent = panel.dataset.textCopyFailed;
        }
      );
    });
  }
})();

/* “Bu sonuç sana uydu mu?”: sends the answer in place; without JS the form posts normally. */
(function () {
  "use strict";

  var panel = document.querySelector("[data-feedback]");
  if (!panel) return;

  var form = panel.querySelector("[data-feedback-form]");
  var status = panel.querySelector("[data-feedback-status]");
  var buttons = form.querySelectorAll("button[name=fit]");
  var token = form.querySelector("input[name=csrfmiddlewaretoken]").value;

  function mark(value) {
    buttons.forEach(function (button) {
      var on = button.value === value;
      button.classList.toggle("btn-primary", on);
      button.classList.toggle("btn-secondary", !on);
      button.setAttribute("aria-pressed", on ? "true" : "false");
    });
  }

  form.addEventListener("submit", function (event) {
    var button = event.submitter;
    if (!button || button.name !== "fit") return; // let the browser post it
    event.preventDefault();
    var body = new FormData();
    body.append("fit", button.value);
    form.setAttribute("aria-busy", "true");
    fetch(form.action, {
      method: "POST",
      credentials: "same-origin",
      headers: { "X-CSRFToken": token, Accept: "application/json" },
      body: body,
    })
      .then(function (response) {
        if (!response.ok) throw new Error(String(response.status));
        mark(button.value);
        status.textContent = panel.dataset.textThanks;
      })
      .catch(function () {
        status.textContent = panel.dataset.textError;
      })
      .then(function () {
        form.removeAttribute("aria-busy");
      });
  });
})();
