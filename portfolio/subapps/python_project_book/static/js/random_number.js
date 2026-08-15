document.addEventListener("DOMContentLoaded", () => {
  const startForm = document.getElementById("rn-start-form");
  const guessForm = document.getElementById("rn-guess-form");
  const log = document.getElementById("rn-log");
  const guessInput = document.getElementById("rn-guess-input");
  const topInput = document.getElementById("rn-top-input");

  if (!startForm) return;

  function print(line) {
    log.textContent += (log.textContent ? "\n" : "") + line;
    log.scrollTop = log.scrollHeight;
  }

  startForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const top = topInput.value;
    const res = await fetch("/play/random-number/start", {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: `top_of_range=${encodeURIComponent(top)}`,
    });
    const data = await res.json();
    if (data.error) {
      print("Error: " + data.error);
      return;
    }
    log.textContent = "";
    print(`New game started. I'm thinking of a number between 0 and ${data.top_of_range - 1}.`);
    guessForm.classList.remove("hidden-area");
    guessInput.disabled = false;
    guessInput.value = "";
    guessInput.focus();
  });

  guessForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const guess = guessInput.value;
    if (guess === "") return;
    const res = await fetch("/play/random-number/guess", {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: `guess=${encodeURIComponent(guess)}`,
    });
    const data = await res.json();
    if (data.error) {
      print("Error: " + data.error);
      return;
    }
    if (data.result === "correct") {
      print(`You are correct! You got it in ${data.guesses} guesses.`);
      guessInput.disabled = true;
    } else if (data.result === "above") {
      print(`Guess #${data.guesses} (${guess}): uhmmm, you were above the number! Better luck next time.`);
    } else {
      print(`Guess #${data.guesses} (${guess}): you were below the number! Better luck next time.`);
    }
    guessInput.value = "";
    guessInput.focus();
  });
});
