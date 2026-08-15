document.addEventListener("DOMContentLoaded", () => {
  const startForm = document.getElementById("adv-start-form");
  const nameInput = document.getElementById("adv-name-input");
  const storyText = document.getElementById("adv-story-text");
  const choicesEl = document.getElementById("adv-choices");
  const restartBtn = document.getElementById("adv-restart-btn");

  if (!startForm) return;

  function renderChoices(choices) {
    choicesEl.innerHTML = "";
    choices.forEach((choice) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "btn btn-outline";
      btn.textContent = choice[0].toUpperCase() + choice.slice(1);
      btn.addEventListener("click", () => makeChoice(choice));
      choicesEl.appendChild(btn);
    });
  }

  async function makeChoice(choice) {
    const res = await fetch("/play/adventure/choose", {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: `choice=${encodeURIComponent(choice)}`,
    });
    const data = await res.json();
    storyText.textContent = data.text;
    if (data.ending) {
      choicesEl.innerHTML = "";
      restartBtn.classList.remove("hidden-area");
    } else {
      renderChoices(data.choices);
    }
  }

  startForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const name = nameInput.value.trim() || "Adventurer";
    const res = await fetch("/play/adventure/start", {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: `name=${encodeURIComponent(name)}`,
    });
    const data = await res.json();
    startForm.classList.add("hidden-area");
    restartBtn.classList.add("hidden-area");
    storyText.textContent = `Welcome to the adventure, ${data.name}! ${data.text}`;
    renderChoices(data.choices);
  });

  restartBtn.addEventListener("click", () => {
    restartBtn.classList.add("hidden-area");
    startForm.classList.remove("hidden-area");
    storyText.textContent = "";
    choicesEl.innerHTML = "";
    nameInput.focus();
  });
});
