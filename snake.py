"""Snake game. Arrow keys to move, space to restart."""
import random
import turtle

SIZE = 20    # size of one grid square in pixels
LIMIT = 14   # the board runs from -LIMIT to LIMIT squares
DELAY = 120  # milliseconds between moves; lower is faster

UP, DOWN, LEFT, RIGHT = (0, 1), (0, -1), (-1, 0), (1, 0)


def new_food(snake):
    """Pick a random square that the snake is not on, or None if the board is full."""
    free = [(x, y)
            for x in range(-LIMIT, LIMIT + 1)
            for y in range(-LIMIT, LIMIT + 1)
            if (x, y) not in snake]
    return random.choice(free) if free else None


def step(snake, direction, food):
    """Move one square. Returns (new_snake, ate_food, crashed)."""
    head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
    ate = head == food
    # The tail moves out of the way unless the snake is growing.
    body = snake if ate else snake[:-1]
    crashed = head in body or abs(head[0]) > LIMIT or abs(head[1]) > LIMIT
    return [head] + body, ate, crashed


def main():
    screen = turtle.Screen()
    screen.title("Snake")
    screen.setup(640, 680)
    screen.bgcolor("black")
    screen.tracer(0)  # draw only when update() is called

    pen = turtle.Turtle(visible=False)
    pen.penup()

    game = {}

    def reset():
        snake = [(0, 0), (-1, 0), (-2, 0)]
        game.update(snake=snake, direction=RIGHT, next=RIGHT,
                    food=new_food(snake), score=0, over=False)

    def turn(direction):
        dx, dy = game["direction"]
        if direction != (-dx, -dy):  # the snake cannot reverse into itself
            game["next"] = direction

    def square(position, colour):
        x, y = position[0] * SIZE, position[1] * SIZE
        pen.goto(x - SIZE / 2 + 1, y - SIZE / 2 + 1)
        pen.color(colour)
        pen.begin_fill()
        for _ in range(4):
            pen.forward(SIZE - 2)
            pen.left(90)
        pen.end_fill()

    def draw():
        pen.clear()
        edge = LIMIT * SIZE + SIZE / 2
        pen.goto(-edge, -edge)
        pen.color("grey")
        pen.pendown()
        for _ in range(4):
            pen.forward(edge * 2)
            pen.left(90)
        pen.penup()
        if game["food"]:
            square(game["food"], "red")
        for part in game["snake"]:
            square(part, "green")
        pen.goto(0, edge + 8)
        pen.color("white")
        text = f"Score: {game['score']}"
        if game["over"]:
            text += "   Game over! Press space"
        pen.write(text, align="center", font=("Arial", 16, "bold"))
        screen.update()

    def tick():
        if not game["over"]:
            game["direction"] = game["next"]
            snake, ate, crashed = step(game["snake"], game["direction"], game["food"])
            if crashed:
                game["over"] = True
            else:
                game["snake"] = snake
                if ate:
                    game["score"] += 1
                    game["food"] = new_food(snake)
                    game["over"] = game["food"] is None
        draw()
        screen.ontimer(tick, DELAY)

    def restart():
        if game["over"]:
            reset()

    for key, direction in (("Up", UP), ("Down", DOWN), ("Left", LEFT), ("Right", RIGHT)):
        screen.onkeypress(lambda d=direction: turn(d), key)
    screen.onkeypress(restart, "space")
    screen.listen()

    reset()
    tick()
    screen.mainloop()


if __name__ == "__main__":
    main()
