from turtle import Turtle, mainloop

class Sprite(Turtle):
    def __init__(self, x, y, shape='classic'):
        super().__init__(shape=shape)
        self.penup()
        self.goto(x, y)

    def is_collide(self, other):
        d = self.distance(other.xcor(), other.ycor())
        return d < 30

class Obstacle(Sprite):
    def __init__(self, x, y):
        super().__init__(x, y, shape='square')
        self.color('red')

player = Sprite(0, -200, 'circle')
player.color('orange')

step = 5
scr = player.getscreen()
def stepLeft():
    player.goto(player.xcor() - step, player.ycor())

def stepRight():
    player.goto(player.xcor() + step, player.ycor())

def stepUp():
    player.goto(player.xcor(), player.ycor() + step)

def stepDown():
    player.goto(player.xcor(), player.ycor() - step)

scr.onkey(stepLeft, 'Left')
scr.onkey(stepRight, 'Right')
scr.onkey(stepUp, 'Up')
scr.onkey(stepDown, 'Down')

goal = Sprite(0, 200, 'triangle')
goal.color('green')

obstacle1 = Obstacle(-100, 20)
obstacle2 = Obstacle(100, -30)

scr.listen()
mainloop()