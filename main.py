"""
Snake Game
----------
Classic Snake built with Python's built-in `turtle` module.
No extra installs required — just run: python snake_game.py

Controls:
  W / Up Arrow    - move up
  S / Down Arrow  - move down
  A / Left Arrow  - move left
  D / Right Arrow - move right
  Space           - pause / resume
  R               - restart after game over

Goal: eat the food to grow and score points. Avoid hitting the
walls or your own tail!
"""

import turtle
import random
import time

# ---------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------
WIDTH, HEIGHT = 600, 600
CELL_SIZE = 20
GAME_SPEED = 0.10  # seconds between moves (lower = faster)

BG_COLOR = "black"
SNAKE_COLOR = "lime green"
HEAD_COLOR = "yellow green"
FOOD_COLOR = "red"
TEXT_COLOR = "white"

# ---------------------------------------------------------------
# Screen setup
# ---------------------------------------------------------------
screen = turtle.Screen()
screen.title("Snake Game")
screen.bgcolor(BG_COLOR)
screen.setup(width=WIDTH, height=HEIGHT)
screen.tracer(0)  # turn off automatic screen updates for smooth animation

# ---------------------------------------------------------------
# Score display
# ---------------------------------------------------------------
score = 0
high_score = 0

pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color(TEXT_COLOR)
pen.penup()
pen.hideturtle()
pen.goto(0, HEIGHT / 2 - 40)


def update_scoreboard():
    pen.clear()
    pen.write(
        f"Score: {score}   High Score: {high_score}",
        align="center",
        font=("Courier", 18, "normal"),
    )


update_scoreboard()

# ---------------------------------------------------------------
# Snake head
# ---------------------------------------------------------------
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color(HEAD_COLOR)
head.penup()
head.goto(0, 0)
head.direction = "stop"

segments = []  # body segments

# ---------------------------------------------------------------
# Food
# ---------------------------------------------------------------
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color(FOOD_COLOR)
food.penup()


def place_food():
    """Move the food to a random grid-aligned position."""
    half_w = int((WIDTH / 2 - CELL_SIZE) // CELL_SIZE)
    half_h = int((HEIGHT / 2 - CELL_SIZE) // CELL_SIZE)
    x = random.randint(-half_w, half_w) * CELL_SIZE
    y = random.randint(-half_h, half_h) * CELL_SIZE
    food.goto(x, y)


place_food()

# ---------------------------------------------------------------
# Movement controls
# ---------------------------------------------------------------
paused = False
game_over = False


def go_up():
    if head.direction != "down":
        head.direction = "up"


def go_down():
    if head.direction != "up":
        head.direction = "down"


def go_left():
    if head.direction != "right":
        head.direction = "left"


def go_right():
    if head.direction != "left":
        head.direction = "right"


def toggle_pause():
    global paused
    if not game_over:
        paused = not paused


def restart_game():
    global game_over
    if game_over:
        reset_game()


def move():
    if head.direction == "up":
        head.sety(head.ycor() + CELL_SIZE)
    elif head.direction == "down":
        head.sety(head.ycor() - CELL_SIZE)
    elif head.direction == "left":
        head.setx(head.xcor() - CELL_SIZE)
    elif head.direction == "right":
        head.setx(head.xcor() + CELL_SIZE)


screen.listen()
screen.onkeypress(go_up, "w")
screen.onkeypress(go_up, "Up")
screen.onkeypress(go_down, "s")
screen.onkeypress(go_down, "Down")
screen.onkeypress(go_left, "a")
screen.onkeypress(go_left, "Left")
screen.onkeypress(go_right, "d")
screen.onkeypress(go_right, "Right")
screen.onkeypress(toggle_pause, "space")
screen.onkeypress(restart_game, "r")

# ---------------------------------------------------------------
# Game over display
# ---------------------------------------------------------------
game_over_pen = turtle.Turtle()
game_over_pen.speed(0)
game_over_pen.color(TEXT_COLOR)
game_over_pen.penup()
game_over_pen.hideturtle()
game_over_pen.goto(0, 0)


def show_game_over():
    game_over_pen.clear()
    game_over_pen.write(
        "GAME OVER\nPress R to restart",
        align="center",
        font=("Courier", 24, "bold"),
    )


def reset_game():
    global score, game_over, paused

    time.sleep(0.2)
    head.goto(0, 0)
    head.direction = "stop"

    for segment in segments:
        segment.hideturtle()
    segments.clear()

    score = 0
    game_over = False
    paused = False
    game_over_pen.clear()
    update_scoreboard()
    place_food()


# ---------------------------------------------------------------
# Main game loop
# ---------------------------------------------------------------
def main_loop():
    global score, high_score, game_over

    if not game_over and not paused:
        screen.update()

        # Check border collisions
        if (
            head.xcor() > WIDTH / 2 - CELL_SIZE
            or head.xcor() < -WIDTH / 2
            or head.ycor() > HEIGHT / 2 - CELL_SIZE
            or head.ycor() < -HEIGHT / 2
        ):
            game_over = True
            show_game_over()

        # Check food collision
        if head.distance(food) < CELL_SIZE:
            place_food()

            new_segment = turtle.Turtle()
            new_segment.speed(0)
            new_segment.shape("square")
            new_segment.color(SNAKE_COLOR)
            new_segment.penup()
            segments.append(new_segment)

            score += 10
            if score > high_score:
                high_score = score
            update_scoreboard()

        # Move body segments (each follows the one in front of it)
        for i in range(len(segments) - 1, 0, -1):
            x = segments[i - 1].xcor()
            y = segments[i - 1].ycor()
            segments[i].goto(x, y)

        if segments:
            segments[0].goto(head.xcor(), head.ycor())

        move()

        # Check self collision
        for segment in segments:
            if segment.distance(head) < CELL_SIZE / 2:
                game_over = True
                show_game_over()

    else:
        screen.update()

    screen.ontimer(main_loop, int(GAME_SPEED * 1000))


# Kick off the loop and hand control to the Tk event loop
main_loop()
turtle.done()