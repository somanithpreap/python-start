from turtle import *

# Set up the turtle
t = Turtle()
t.color('blue')
t.pensize(5)
t.shape('circle')
t.pendown()
t.speed(3)

step = 5

# Event handler for mouse drag
def draw(x, y):
  t.goto(x, y)

t.ondrag(draw)

# Event handler for clicking anywhere on the screen
def move(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()

# Create an overlay screen
scr = t.getscreen()
scr.onscreenclick(move)

# Handle keyboard events
def setRed():
    t.color('red')

def setGreen():
    t.color('green')

def setBlue():
    t.color('blue')

scr.onkey(setRed, 'r')
scr.onkey(setGreen, 'g')
scr.onkey(setBlue, 'b')

def stepLeft():
    t.goto(t.xcor() - step, t.ycor())

def stepRight():
    t.goto(t.xcor() + step, t.ycor())

def stepUp():
    t.goto(t.xcor(), t.ycor() + step)

def stepDown():
    t.goto(t.xcor(), t.ycor() - step)

scr.onkey(stepLeft, 'Left')
scr.onkey(stepRight, 'Right')
scr.onkey(stepUp, 'Up')
scr.onkey(stepDown, 'Down')

def increaseStep():
    global step
    step += 1
    print(step)

def decreaseStep():
    global step
    step -= 1
    print(step)

scr.onkey(increaseStep, '+')
scr.onkey(decreaseStep, '-')

scr.listen()
mainloop()