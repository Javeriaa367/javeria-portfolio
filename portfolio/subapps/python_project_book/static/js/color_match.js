document.addEventListener("DOMContentLoaded", () => {
  const startBtn = document.getElementById("cm-start-btn");
  const swatchWrap = document.getElementById("cm-swatches");
  const slotsWrap = document.getElementById("cm-slots");
  const submitBtn = document.getElementById("cm-submit-btn");
  const log = document.getElementById("cm-log");
  const status = document.getElementById("cm-status");

  if (!startBtn) return;

  const SWATCH_COLORS = { R: "#d64545", G: "#3f9a4c", B: "#3b6fd6", Y: "#d6b93b", O: "#e08a2e", P: "#8a4fd6" };

  let codeLength = 4;
  let colors = [];
  let colorNames = {};
  let tries = 10;
  let currentGuess = [];
  let gameOver = true;

  function print(line, cls) {
    const p = document.createElement("div");
    p.className = "result-line" + (cls ? " " + cls : "");
    p.textContent = line;
    log.appendChild(p);
    log.scrollTop = log.scrollHeight;
  }

  function renderSlots() {
    slotsWrap.innerHTML = "";
    for (let i = 0; i < codeLength; i++) {
      const slot = document.createElement("div");
      slot.className = "guess-slot";
      slot.textContent = currentGuess[i] || "?";
      if (currentGuess[i]) {
        slot.style.background = SWATCH_COLORS[currentGuess[i]];
        slot.style.color = "#fff";
        slot.style.borderStyle = "solid";
      }
      slotsWrap.appendChild(slot);
    }
    submitBtn.disabled = currentGuess.length !== codeLength || gameOver;
  }

  function renderSwatches() {
    swatchWrap.innerHTML = "";
    colors.forEach((c) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "color-swatch";
      btn.style.background = SWATCH_COLORS[c] || "#888";
      btn.title = colorNames[c] || c;
      btn.textContent = c;
      btn.disabled = gameOver;
      btn.addEventListener("click", () => {
        if (gameOver) return;
        if (currentGuess.length < codeLength) {
          currentGuess.push(c);
          renderSlots();
        }
      });
      swatchWrap.appendChild(btn);
    });
  }

  startBtn.addEventListener("click", async () => {
    const res = await fetch("/play/color-match/start", { method: "POST" });
    const data = await res.json();
    colors = data.colors;
    colorNames = data.color_names;
    codeLength = data.code_length;
    tries = data.tries;
    currentGuess = [];
    gameOver = false;
    log.innerHTML = "";
    status.textContent = `Attempt 0 of ${tries} — pick ${codeLength} colors`;
    renderSwatches();
    renderSlots();
    startBtn.textContent = "Restart game";
  });

  document.getElementById("cm-clear-btn").addEventListener("click", () => {
    if (gameOver) return;
    currentGuess = [];
    renderSlots();
  });

  submitBtn.addEventListener("click", async () => {
    if (currentGuess.length !== codeLength || gameOver) return;
    const body = currentGuess.map((c) => `guess=${encodeURIComponent(c)}`).join("&");
    const res = await fetch("/play/color-match/guess", {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body,
    });
    const data = await res.json();
    if (data.error) {
      print("Error: " + data.error, "lose");
      return;
    }
    print(
      `Attempt ${data.attempt}: [${currentGuess.join(" ")}] — Correct position: ${data.correct_position}, Wrong position: ${data.incorrect_position}`
    );
    status.textContent = `Attempt ${data.attempt} of ${tries}`;

    if (data.won) {
      print(`Congratulations! You guessed the code in ${data.attempt} tries!`, "win");
      gameOver = true;
    } else if (data.finished) {
      print(`Out of tries. The correct code was: ${data.code.join(" ")}`, "lose");
      gameOver = true;
    }
    currentGuess = [];
    renderSlots();
    renderSwatches();
  });
});
