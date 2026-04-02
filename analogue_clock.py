import turtle
import time
import math

# Screen Setup
screen = turtle.Screen()
screen.bgcolor("white")
screen.title("Analog Clock")

# Create the turtle for drawing the clock
clock = turtle.Turtle()
clock.hideturtle()
# Function to draw the clock face
def draw_clock_face():
    clock.penup()
    clock.goto(0, -250)
    clock.pendown()
    clock.color("brown")
    clock.pensize(5)
    clock.circle(250)  # Draw the clock's outer circle

    # Draw the clock numbers (1 to 12)
    clock.penup()
    clock.goto(0, 0)
    clock.setheading(0)

    for i in range(1, 13):
        angle = math.radians(i * 30)  # Each number is 30 degrees apart
        clock.penup()
        clock.goto(0, 0)
        clock.setheading(90 - (i * 30))  # Set the correct angle
        clock.forward(200)
        clock.write(str(i), align="center", font=("Arial", 20, "normal"))
        clock.backward(200)

# Create the turtle for the clock hands
hands = turtle.Turtle()
hands.shape("triangle")
hands.shapesize(0.5, 1, 1)
hands.speed(0)

# Function to draw the hands of the clock
def draw_hand(length, width, color):
    hands.penup()
    hands.goto(0, 0)
    hands.setheading(90)  # Point upwards (12 o'clock)
    hands.pendown()
    hands.color(color)
    hands.pensize(width)
    hands.forward(length)
    hands.backward(length)

# Function to move hands
def move_hands():
    while True:
        current_time = time.localtime()
        hour = current_time.tm_hour
        minute = current_time.tm_min
        second = current_time.tm_sec

        # Move the second hand
        hands.clear()
        hands.penup()
        hands.goto(0, 0)
        hands.setheading(90 - (second * 6))  # 360 / 60 = 6 degrees per second
        hands.pendown()
        hands.color("green")
        hands.pensize(2)
        hands.forward(240)
        hands.backward(240)

        # Move the minute hand
        hands.penup()
        hands.goto(0, 0)
        hands.setheading(90 - (minute * 6))  # 360 / 60 = 6 degrees per minute
        hands.pendown()
        hands.color("blue")
        hands.pensize(4)
        hands.forward(200)
        hands.backward(200)

        # Move the hour hand
        hands.penup()
        hands.goto(0, 0)
        hands.setheading(90 - ((hour % 12 + minute / 60) * 30))  # 360 / 12 = 30 degrees per hour
        hands.pendown()
        hands.color("black")
        hands.pensize(6)
        hands.forward(150)
        hands.backward(150)

        time.sleep(1)  # Update every second

# Draw the clock face and the hands
draw_clock_face()
move_hands()

# Keep the window open
turtle.done()
