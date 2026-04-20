from turtle import Turtle
import random
from scoreBoard import scoreBoard
class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.penup()
        self.shapesize(stretch_wid=0.5,stretch_len=0.5)
        self.color("white")
        self.speed("fastest")
        self.goto(random.randrange(-280,280),random.randrange(-280,280))

    def refreshFood(self):
        random_x = random.randrange(-280, 280)
        random_y = random.randrange(-280, 280)
        self.goto(random_x, random_y)
