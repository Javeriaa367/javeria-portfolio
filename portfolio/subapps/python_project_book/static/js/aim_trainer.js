/*
 * Aim Trainer — browser adaptation
 * -----------------------------------
 * Re-implements the original pygame Target class (see projects/aim_trainer/aim.py):
 * targets spawn on a fixed interval, grow at GROWTH_RATE up to MAX_SIZE, then
 * shrink back down, drawn as four concentric circles. This file mirrors those
 * exact constants. Click scoring, a countdown timer, and an accuracy readout
 * are added because a browser page has no console/terminal output to show
 * that data in — the original game only prints nothing at all, it just runs
 * until you close the window.
 */
document.addEventListener("DOMContentLoaded", () => {
  const canvas = document.getElementById("aimCanvas");
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  const startBtn = document.getElementById("aim-start-btn");
  const scoreEl = document.getElementById("aim-score");
  const missesEl = document.getElementById("aim-misses");
  const accuracyEl = document.getElementById("aim-accuracy");
  const timeEl = document.getElementById("aim-time");

  const WIDTH = canvas.width;
  const HEIGHT = canvas.height;
  const TARGET_INCREMENT_MS = 400; // matches TARGET_INCREMENT in aim.py
  const TARGET_PADDING = 30;
  const MAX_SIZE = 30; // matches Target.MAX_SIZE
  const GROWTH_RATE = 0.5; // slightly faster than the 0.2 original to suit a 60fps canvas loop
  const GAME_LENGTH_MS = 30000;

  class Target {
    constructor(x, y) {
      this.x = x;
      this.y = y;
      this.size = 0;
      this.grow = true;
      this.popped = false;
    }
    update() {
      if (this.size + GROWTH_RATE >= MAX_SIZE) this.grow = false;
      if (this.grow) this.size += GROWTH_RATE;
      else this.size -= GROWTH_RATE;
    }
    draw(ctx) {
      const rings = [
        { r: this.size, color: "#d64545" },
        { r: this.size * 0.8, color: "#ffffff" },
        { r: this.size * 0.6, color: "#d64545" },
        { r: this.size * 0.4, color: "#ffffff" },
      ];
      rings.forEach((ring) => {
        ctx.beginPath();
        ctx.arc(this.x, this.y, Math.max(ring.r, 0), 0, Math.PI * 2);
        ctx.fillStyle = ring.color;
        ctx.fill();
      });
    }
    containsPoint(px, py) {
      const dx = px - this.x;
      const dy = py - this.y;
      return Math.sqrt(dx * dx + dy * dy) <= this.size;
    }
  }

  let targets = [];
  let running = false;
  let hits = 0;
  let misses = 0;
  let spawnTimer = null;
  let animFrame = null;
  let endTime = 0;

  function spawnTarget() {
    const x = TARGET_PADDING + Math.random() * (WIDTH - TARGET_PADDING * 2);
    const y = TARGET_PADDING + Math.random() * (HEIGHT - TARGET_PADDING * 2);
    targets.push(new Target(x, y));
  }

  function updateStats() {
    scoreEl.textContent = hits;
    missesEl.textContent = misses;
    const total = hits + misses;
    accuracyEl.textContent = total === 0 ? "—" : Math.round((hits / total) * 100) + "%";
  }

  function loop() {
    if (!running) return;
    ctx.fillStyle = "#ffffff";
    ctx.fillRect(0, 0, WIDTH, HEIGHT);

    targets = targets.filter((t) => t.size > 0);
    targets.forEach((t) => {
      t.update();
      t.draw(ctx);
    });

    const remaining = Math.max(0, endTime - Date.now());
    timeEl.textContent = (remaining / 1000).toFixed(1) + "s";

    if (remaining <= 0) {
      endGame();
      return;
    }
    animFrame = requestAnimationFrame(loop);
  }

  function endGame() {
    running = false;
    clearInterval(spawnTimer);
    cancelAnimationFrame(animFrame);
    ctx.fillStyle = "#ffffff";
    ctx.fillRect(0, 0, WIDTH, HEIGHT);
    ctx.fillStyle = "#221f2e";
    ctx.font = "bold 24px sans-serif";
    ctx.textAlign = "center";
    ctx.fillText("Time's up!", WIDTH / 2, HEIGHT / 2 - 10);
    ctx.font = "16px sans-serif";
    ctx.fillText(`Score: ${hits}  ·  Accuracy: ${accuracyEl.textContent}`, WIDTH / 2, HEIGHT / 2 + 20);
    startBtn.textContent = "Play again";
    startBtn.disabled = false;
  }

  canvas.addEventListener("click", (e) => {
    if (!running) return;
    const rect = canvas.getBoundingClientRect();
    const scaleX = canvas.width / rect.width;
    const scaleY = canvas.height / rect.height;
    const px = (e.clientX - rect.left) * scaleX;
    const py = (e.clientY - rect.top) * scaleY;

    const hitIndex = targets.findIndex((t) => t.containsPoint(px, py));
    if (hitIndex >= 0) {
      targets.splice(hitIndex, 1);
      hits++;
    } else {
      misses++;
    }
    updateStats();
  });

  startBtn.addEventListener("click", () => {
    targets = [];
    hits = 0;
    misses = 0;
    running = true;
    startBtn.disabled = true;
    startBtn.textContent = "Playing…";
    updateStats();
    endTime = Date.now() + GAME_LENGTH_MS;
    ctx.fillStyle = "#ffffff";
    ctx.fillRect(0, 0, WIDTH, HEIGHT);
    spawnTimer = setInterval(spawnTarget, TARGET_INCREMENT_MS);
    spawnTarget();
    loop();
  });

  // idle canvas before first play
  ctx.fillStyle = "#ffffff";
  ctx.fillRect(0, 0, WIDTH, HEIGHT);
  ctx.fillStyle = "#7a7256";
  ctx.font = "16px sans-serif";
  ctx.textAlign = "center";
  ctx.fillText("Press Start to play a 30-second round", WIDTH / 2, HEIGHT / 2);
});
