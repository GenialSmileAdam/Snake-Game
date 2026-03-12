from turtle import Screen
import time
from snake import Snake
from food import Food
from score import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("My snake game")
colors = ["white", "red"]
game_continue = True
screen.tracer(0)

snake = Snake()
food = Food()
score_board = Scoreboard()

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")
screen.onkey(screen.exitonclick, "t")


while game_continue:
    screen.update()
    time.sleep(0.08)
    screen.listen()
    snake.move()

#     detect collision  with food
    if snake.head.distance(food) <= 15:
        food.resurrect()
        snake.extend()
        score_board.clear()
        score_board.increase_score()
#   detect collision with wall
    if (snake.head.xcor() > 290 or snake.head.xcor() < -290 or snake.head.ycor() > 290 or
            snake.head.ycor() < -290):
        score_board.reset()
        snake.reset_snake()
    # detect collision with tail:
    for square in snake.squares[1:]:
        if snake.head.distance(square) < 10:
            score_board.reset()
            snake.reset_snake()
screen.exitonclick()
