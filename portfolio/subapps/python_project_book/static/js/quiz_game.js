document.addEventListener("DOMContentLoaded", () => {
  const startBtn = document.getElementById("quiz-start-btn");
  const form = document.getElementById("quiz-answer-form");
  const questionEl = document.getElementById("quiz-question");
  const input = document.getElementById("quiz-answer-input");
  const log = document.getElementById("quiz-log");
  const progress = document.getElementById("quiz-progress");

  if (!startBtn) return;

  function print(line, cls) {
    const p = document.createElement("div");
    p.className = "result-line" + (cls ? " " + cls : "");
    p.textContent = line;
    log.appendChild(p);
    log.scrollTop = log.scrollHeight;
  }

  startBtn.addEventListener("click", async () => {
    const res = await fetch("/play/quiz/start", { method: "POST" });
    const data = await res.json();
    log.innerHTML = "";
    questionEl.textContent = data.question;
    progress.textContent = `Question 1 of ${data.total}`;
    form.classList.remove("hidden-area");
    input.disabled = false;
    input.value = "";
    input.focus();
    startBtn.textContent = "Restart quiz";
  });

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const answer = input.value.trim();
    if (!answer) return;
    const res = await fetch("/play/quiz/answer", {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: `answer=${encodeURIComponent(answer)}`,
    });
    const data = await res.json();
    print(
      (data.correct ? "\u2713 " : "\u2717 ") + `"${answer}" — ${data.correct ? "correct" : "incorrect"}`,
      data.correct ? "win" : "lose"
    );

    if (data.finished) {
      print(`You scored ${data.score} out of ${data.total} (${data.percentage}%).`, "win");
      questionEl.textContent = "Quiz complete — press Restart quiz to try again.";
      form.classList.add("hidden-area");
      progress.textContent = "";
    } else {
      questionEl.textContent = data.question;
      progress.textContent = `Score so far: ${data.score} — next question`;
      input.value = "";
      input.focus();
    }
  });
});
