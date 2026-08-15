"""
Aim Trainer - Original Project
----------------------------------
This is the original pygame desktop game, unchanged. It opens a
window with growing-then-shrinking targets that spawn every 400ms.

Pygame renders to a native desktop window, not a browser, so it
can't run inside a Flask page. This file is kept exactly as
written so you (or anyone cloning the repo) can run the real
original game locally:

    pip install pygame
    python aim.py

The portfolio's browser demo (see static/js/aim_trainer.js) is an
honest re-implementation of the same target-growth logic in
JavaScript/canvas, with click-to-score, a timer, and an accuracy
readout added on top since a browser page has no click/miss
tracking to show by default. It is a web *adaptation*, not a
claim that pygame is running in the browser.
"""
import pygame
import random

pygame.init()

WIDTH, HEIGHT = 800, 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Aim Trainer")

TARGET_INCREMENT = 400
TARGET_EVENT = pygame.USEREVENT
TARGET_PADDING = 40


class Target:
    MAX_SIZE = 30
    GROWTH_RATE = 0.2
    COLOR = "red"
    SECOND_COLOR = "white"

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 0
        self.grow = True

    def update(self):
        if self.size + self.GROWTH_RATE >= self.MAX_SIZE:
            self.grow = False

        if self.grow:
            self.size += self.GROWTH_RATE
        else:
            self.size -= self.GROWTH_RATE

    def draw(self, win):
        pygame.draw.circle(win, self.COLOR, (self.x, self.y), int(self.size))
        pygame.draw.circle(win, self.SECOND_COLOR, (self.x, self.y), int(self.size * 0.8))
        pygame.draw.circle(win, self.COLOR, (self.x, self.y), int(self.size * 0.6))
        pygame.draw.circle(win, self.SECOND_COLOR, (self.x, self.y), int(self.size * 0.4))


def draw_window(win, targets):
    win.fill("white")

    for target in targets:
        target.draw(win)

    pygame.display.update()


def main():
    run = True
    targets = []

    pygame.time.set_timer(TARGET_EVENT, TARGET_INCREMENT)

    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if event.type == TARGET_EVENT:
                x = random.randint(TARGET_PADDING, WIDTH - TARGET_PADDING)
                y = random.randint(TARGET_PADDING, HEIGHT - TARGET_PADDING)

                targets.append(Target(x, y))

        for target in targets:
            target.update()

        draw_window(WIN, targets)

    pygame.quit()


if __name__ == "__main__":
    main()
