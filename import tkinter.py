import tkinter
import random

#game constrant 
game_width = 600
game_hieght = 400
speed = 500
space_size = 0
body_parts = 3
snake_color = "#00ff00"
food_color = "#ff0000"
background_color = "#000000"

class snakes:
    def __init__(self):
        self.body_size = body_parts
        self .coardinator
        self.squares = []

        for i in range(0,body_parts):
            self.coardinator.append([0, 0])
for x,y self .coardinator:
    square=canvas.create_rectangle(x,y,x +SPACE_SIZE<Y + SPACE_SIZE,fill=SNAKE_COLOR,TAG="SNAKE")
    self.square.append(square)
class food:
    def__init__(self):
    x=random.randint(0,(game_width//space))
    y=random.randint(0,(game_hieght))
    self.coardinator=[x,y]
    canvas.create_oval(x,y,x +space_size,y+space_size,fill=food color,tag='food')

def  next_turn(snake,food):
        if direction=='up':
             y-+space_size
        elif direction=="down":
             y+=space_size
        elif direction=='left':
             
             
