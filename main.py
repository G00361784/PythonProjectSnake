import time
from food import Food
from snake import Snake
from turtle import Screen
from scoreBoard import scoreBoard

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.tracer(0)

snake = Snake()
food = Food()
scoreboard = scoreBoard()

with open("txt.txt", mode="a") as file:
    file.write("Bye")


screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    snake.move()
    screen.update()
    # Detect collision with food
    if snake.segments[0].distance(food) < 15:
        food.refreshFood()
        snake.extend()
        scoreboard.increase_score()
    #detect collision with wall
    if snake.segments[0].xcor() > 280 or snake.segments[0].xcor() < -280 or snake.segments[0].ycor() > 280 or snake.segments[0].ycor() < -280:
        game_is_on = False
        scoreboard.game_over()
    #detect collsion with tail
    #if head collides with tail
    for segment in snake.segments[1:]:
        if snake.segments[0].distance(segment) < 10:
            game_is_on = False
            scoreboard.game_over()

screen.exitonclick()