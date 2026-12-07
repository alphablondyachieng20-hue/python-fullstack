import turtle

# Setup the screen
screen = turtle.Screen()
screen.title("Drawing a Human")
screen.bgcolor("white")

# Setup the pen
pen = turtle.Turtle()
pen.speed(3) # Set drawing speed (1 is slow, 10 is fast)
pen.pensize(3)

# --- Draw the Head ---
pen.penup()
pen.goto(0, 100) # Move to the top
pen.pendown()
pen.circle(40) # Draw a circle for the head

# --- Draw the Body ---
pen.penup()
pen.goto(0, 60) # Move to the neck
pen.pendown()
pen.goto(0, -50) # Draw down to the waist

# --- Draw the Arms ---
pen.penup()
pen.goto(0, 30) # Move to the shoulders
pen.pendown()
pen.goto(-60, -10) # Left arm
pen.penup()
pen.goto(0, 30)
pen.pendown()
pen.goto(60, -10) # Right arm

# --- Draw the Legs ---
pen.penup()
pen.goto(0, -50) # Move to the waist
pen.pendown()
pen.goto(-40, -120) # Left leg
pen.penup()
pen.goto(0, -50)
pen.pendown()
pen.goto(40, -120) # Right leg

# --- Draw a Smile ---
pen.penup()
pen.goto(-15, 110) # Move inside the head
pen.pendown()
pen.setheading(-60) # Look down-right
pen.circle(20, 120) # Draw an arc for the smile

# Hide the pen arrow and keep the window open
pen.hideturtle()
turtle.done()