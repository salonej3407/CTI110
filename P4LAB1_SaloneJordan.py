
import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("lightblue")

# Create the turtle
house = turtle.Turtle()
house.color("darkgreen")
house.pensize(3)
house.speed(3)

# Draw the square (house) using a while loop
count = 0
while count < 4:
    house.forward(150)
    house.left(90)
    count += 1

# Move to the top-left corner for the roof
house.goto(0, 150)

# Draw the triangle (roof) using a for loop
house.color("brown")
for i in range(3):
    house.forward(150)
    house.left(120)

# Draw the door
house.penup()
house.goto(60, 0)
house.setheading(90)
house.pendown()
house.color("black")
for i in range(2):
    house.forward(75)
    house.right(90)
    house.forward(30)
    house.right(90)

# Draw left window
house.penup()
house.goto(20, 80)
house.setheading(0)
house.pendown()
house.color("blue")
for i in range(4):
    house.forward(30)
    house.left(90)

# Draw right window
house.penup()
house.goto(100, 80)
house.setheading(0)
house.pendown()
for i in range(4):
    house.forward(30)
    house.left(90)

# Hide the turtle
house.hideturtle()

# Keep the window open
turtle.done()