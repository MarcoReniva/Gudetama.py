import turtle
import math
import random
import sys

# --- setup screen ---
try:
    screen = turtle.Screen()
    screen.setup(width=700, height=700)
    screen.title("Cracked Egg with Yolk Character")
except Exception as e:
    print("Could not create turtle screen:", e)
    sys.exit(1)

screen.bgcolor("#fff9c4")  # soft light yellow background
screen.title("Gudetama The Sad Egg")

# --- setup turtle ---
t = turtle.Turtle()
t.speed(0)
t.pensize(5)
t.pencolor("gold")
t.fillcolor("#11141B")
t.penup()
t.goto(60, 370)
t.begin_fill()
t.pendown()
t.fd(250)
t.right(90)
t.fd(750)
t.right(90)
t.fd(650)
t.right(90)
t.fd(750)
t.right(90)
t.fd(400)
t.end_fill()
t.pencolor("gold")     # color of the outline
t.fillcolor("white")    # color of the fill
t.penup()
t.goto(-340, 300) # adjust the size of the nameplate
t.pendown()
t.fd(500)
t.right(90)
t.setheading(30)
t.fd(130)
t.penup()
# --- title ---
t.penup()
t.goto(-330, 300)
t.pendown()
t.color("gold")
t.write("Divine Shell of Gudetama", align="left", font=("Comic Sans MS", 27, "bold"))  

# --- Pair of Chopsticks ---
t.pensize(6)
t.color("#8b4513")  #color

# First chopstick
t.penup()
t.goto(180, -80)
t.setheading(30)
t.pendown()
t.forward(100)

# Second chopstick 
t.penup()
t.goto(195, -90)   # small offset to make it parallel
t.setheading(30)
t.pendown()
t.forward(100)

t.hideturtle()


# --- Mini Sunny-Side-Up Egg ---
egg_x = 140  # horizontal position
egg_y = 340   # vertical position

t.penup()
t.goto(egg_x, egg_y)
t.pendown()
t.color("#f9f6ee")  # egg white
t.begin_fill()

# small irregular egg white
for angle in range(360):
    radius = 25 + random.randint(-2, 2)
    x = radius * math.cos(math.radians(angle))
    y = radius * math.sin(math.radians(angle))
    t.goto(egg_x + x, egg_y + y)

t.end_fill()

# yolk
t.penup()
t.goto(egg_x, egg_y - 10)
t.pendown()
t.color("#f3c13a")
t.begin_fill()
t.circle(10)
t.end_fill()

# yolk highlight
t.penup()
t.goto(egg_x + 5, egg_y + 5)
t.pendown()
t.color("white")
t.begin_fill()
t.circle(3)
t.end_fill()

# --- Mini Sunny-Side-Up Egg (2)---
egg_x = -200  # horizontal position
egg_y = -70   # vertical position

t.penup()
t.goto(egg_x, egg_y)
t.pendown()
t.color("#f9f6ee")  # egg white
t.begin_fill()

# small irregular egg white
for angle in range(360):
    radius = 25 + random.randint(-2, 2)
    x = radius * math.cos(math.radians(angle))
    y = radius * math.sin(math.radians(angle))
    t.goto(egg_x + x, egg_y + y)

t.end_fill()

# yolk
t.penup()
t.goto(egg_x, egg_y - 10)
t.pendown()
t.color("#f3c13a")
t.begin_fill()
t.circle(10)
t.end_fill()

# yolk highlight
t.penup()
t.goto(egg_x + 5, egg_y + 5)
t.pendown()
t.color("white")
t.begin_fill()
t.circle(3)
t.end_fill()

# --- Mini Sunny-Side-Up Egg (3)---
egg_x = -130  # horizontal position
egg_y = 250   # vertical position

t.penup()
t.goto(egg_x, egg_y)
t.pendown()
t.color("#f9f6ee")  # egg white
t.begin_fill()

# small irregular egg white
for angle in range(360):
    radius = 25 + random.randint(-2, 2)
    x = radius * math.cos(math.radians(angle))
    y = radius * math.sin(math.radians(angle))
    t.goto(egg_x + x, egg_y + y)

t.end_fill()

# yolk
t.penup()
t.goto(egg_x, egg_y - 10)
t.pendown()
t.color("#f3c13a")
t.begin_fill()
t.circle(10)
t.end_fill()

# yolk highlight
t.penup()
t.goto(egg_x + 5, egg_y + 5)
t.pendown()
t.color("white")
t.begin_fill()
t.circle(3)
t.end_fill()

# --- Mini Sunny-Side-Up Egg (4)---
egg_x = 100  # horizontal position
egg_y = 200   # vertical position

t.penup()
t.goto(egg_x, egg_y)
t.pendown()
t.color("#f9f6ee")  # egg white
t.begin_fill()

# small irregular egg white
for angle in range(360):
    radius = 25 + random.randint(-2, 2)
    x = radius * math.cos(math.radians(angle))
    y = radius * math.sin(math.radians(angle))
    t.goto(egg_x + x, egg_y + y)

t.end_fill()

# yolk
t.penup()
t.goto(egg_x, egg_y - 10)
t.pendown()
t.color("#f3c13a")
t.begin_fill()
t.circle(10)
t.end_fill()

# yolk highlight
t.penup()
t.goto(egg_x + 5, egg_y + 5)
t.pendown()
t.color("white")
t.begin_fill()
t.circle(3)
t.end_fill()

# --- Mini Sunny-Side-Up Egg (5)---
egg_x = -250 # horizontal position
egg_y = 150   # vertical position

t.penup()
t.goto(egg_x, egg_y)
t.pendown()
t.color("#f9f6ee")  # egg white
t.begin_fill()

# small irregular egg white
for angle in range(360):
    radius = 25 + random.randint(-2, 2)
    x = radius * math.cos(math.radians(angle))
    y = radius * math.sin(math.radians(angle))
    t.goto(egg_x + x, egg_y + y)

t.end_fill()

# yolk
t.penup()
t.goto(egg_x, egg_y - 10)
t.pendown()
t.color("#f3c13a")
t.begin_fill()
t.circle(10)
t.end_fill()

# yolk highlight
t.penup()
t.goto(egg_x + 5, egg_y + 5)
t.pendown()
t.color("white")
t.begin_fill()
t.circle(3)
t.end_fill()

# --- Mini Sunny-Side-Up Egg (6)---
egg_x = 200  # horizontal position
egg_y = 250  # vertical position

t.penup()
t.goto(egg_x, egg_y)
t.pendown()
t.color("#f9f6ee")  # egg white
t.begin_fill()

# small irregular egg white
for angle in range(360):
    radius = 25 + random.randint(-2, 2)
    x = radius * math.cos(math.radians(angle))
    y = radius * math.sin(math.radians(angle))
    t.goto(egg_x + x, egg_y + y)

t.end_fill()

# yolk
t.penup()
t.goto(egg_x, egg_y - 10)
t.pendown()
t.color("#f3c13a")
t.begin_fill()
t.circle(10)
t.end_fill()

# yolk highlight
t.penup()
t.goto(egg_x + 5, egg_y + 5)
t.pendown()
t.color("white")
t.begin_fill()
t.circle(3)
t.end_fill()
# --- Mini Sunny-Side-Up Egg (7)---
egg_x = 240  # horizontal position
egg_y = 130  # vertical position

t.penup()
t.goto(egg_x, egg_y)
t.pendown()
t.color("#f9f6ee")  # egg white
t.begin_fill()

# small irregular egg white
for angle in range(360):
    radius = 25 + random.randint(-2, 2)
    x = radius * math.cos(math.radians(angle))
    y = radius * math.sin(math.radians(angle))
    t.goto(egg_x + x, egg_y + y)

t.end_fill()

# yolk
t.penup()
t.goto(egg_x, egg_y - 10)
t.pendown()
t.color("#f3c13a")
t.begin_fill()
t.circle(10)
t.end_fill()

# yolk highlight
t.penup()
t.goto(egg_x + 5, egg_y + 5)
t.pendown()
t.color("white")
t.begin_fill()
t.circle(3)
t.end_fill()

# --- Mini Sunny-Side-Up Egg (8)---
egg_x = - 250  # horizontal position
egg_y = 260  # vertical position

t.penup()
t.goto(egg_x, egg_y)
t.pendown()
t.color("#f9f6ee")  # egg white
t.begin_fill()

# small irregular egg white
for angle in range(360):
    radius = 25 + random.randint(-2, 2)
    x = radius * math.cos(math.radians(angle))
    y = radius * math.sin(math.radians(angle))
    t.goto(egg_x + x, egg_y + y)

t.end_fill()

# yolk
t.penup()
t.goto(egg_x, egg_y - 10)
t.pendown()
t.color("#f3c13a")
t.begin_fill()
t.circle(10)
t.end_fill()

# yolk highlight
t.penup()
t.goto(egg_x + 5, egg_y + 5)
t.pendown()
t.color("white")
t.begin_fill()
t.circle(3)
t.end_fill()
# --- Mini Sunny-Side-Up Egg (9)---
egg_x = -250 # horizontal position
egg_y = -250  # vertical position

t.penup()
t.goto(egg_x, egg_y)
t.pendown()
t.color("#f9f6ee")  # egg white
t.begin_fill()

# small irregular egg white
for angle in range(360):
    radius = 25 + random.randint(-2, 2)
    x = radius * math.cos(math.radians(angle))
    y = radius * math.sin(math.radians(angle))
    t.goto(egg_x + x, egg_y + y)

t.end_fill()

# yolk
t.penup()
t.goto(egg_x, egg_y - 10)
t.pendown()
t.color("#f3c13a")
t.begin_fill()
t.circle(10)
t.end_fill()

# yolk highlight
t.penup()
t.goto(egg_x + 5, egg_y + 5)
t.pendown()
t.color("white")
t.begin_fill()
t.circle(3)
t.end_fill()


# --- Mini Sunny-Side-Up Egg (10)---
egg_x = 240  # horizontal position
egg_y = -250  # vertical position

t.penup()
t.goto(egg_x, egg_y)
t.pendown()
t.color("#f9f6ee")  # egg white
t.begin_fill()

# small irregular egg white
for angle in range(360):
    radius = 25 + random.randint(-2, 2)
    x = radius * math.cos(math.radians(angle))
    y = radius * math.sin(math.radians(angle))
    t.goto(egg_x + x, egg_y + y)

t.end_fill()

# yolk
t.penup()
t.goto(egg_x, egg_y - 10)
t.pendown()
t.color("#f3c13a")
t.begin_fill()
t.circle(10)
t.end_fill()

# yolk highlight
t.penup()
t.goto(egg_x + 5, egg_y + 5)
t.pendown()
t.color("white")
t.begin_fill()
t.circle(3)
t.end_fill()


# --- Gudetama parameters/ where the program starts to draw gudetama ---
cx, cy = 0, -180
rx, ry = 160, 160
y_cut = cy + 60 # moves the shell downward or upwards
random.seed(2)

def ellipse_point(theta):
    x = cx + rx * math.cos(theta)
    y = cy + ry * math.sin(theta)
    return x, y

# --- yolk/The Body (oval) ---
t.penup()
t.goto(cx, y_cut - 30)
t.pendown()
t.color("#f3c13a")
t.begin_fill()
for i in range(361):
    x = 150 * math.cos(math.radians(i))
    y = 130 * math.sin(math.radians(i))
    t.goto(cx + x, y_cut - 30 + y)
t.end_fill()

# --- top half of cracked egg (resting on Gudetama's head) ---
t.color("#f9f6ee")
t.penup()
top_shell_center_y = y_cut + 140
rx_top, ry_top = 160, 140
random.seed(10)

t.goto(cx - rx_top, top_shell_center_y)
t.begin_fill()
crack_points = 22
for i in range(crack_points + 1):
    frac = i / crack_points
    x = cx - rx_top + (2 * rx_top) * frac
    jag = random.randint(-15, 20)
    y = top_shell_center_y + jag - 40
    t.goto(x, y)

for angle in range(0, 181):
    x = cx + rx_top * math.cos(math.radians(angle))
    y = top_shell_center_y + ry_top * math.sin(math.radians(angle))
    t.goto(x, y)
t.end_fill()

# --- Outline for the top shell ---
t.pensize(4)
t.color("gold")
t.penup()
t.goto(cx - rx_top, top_shell_center_y)
t.pendown()
random.seed(10)
for i in range(crack_points + 1):
    frac = i / crack_points
    x = cx - rx_top + (2 * rx_top) * frac
    jag = random.randint(-15, 20)
    y = top_shell_center_y + jag - 40
    t.goto(x, y)
for angle in range(0, 181):
    x = cx + rx_top * math.cos(math.radians(angle))
    y = top_shell_center_y + ry_top * math.sin(math.radians(angle))
    t.goto(x, y)

# --- arms ---
t.color("#f3c13a")
t.pensize(15)
t.penup()
t.goto(cx - 90, y_cut - 20)
t.setheading(150)
t.pendown()
t.forward(100)
t.setheading(-30)
t.forward(20)

t.penup()
t.goto(cx + 90, y_cut - 20)
t.setheading(30)
t.pendown()
t.forward(80)
t.setheading(30)
t.forward(30)

# --- legs (attached to yolk) ---
t.pensize(18)
t.color("#f3c13a")
t.penup()
t.goto(cx - 60, y_cut - 150)
t.setheading(260)
t.pendown()
t.forward(70)
t.setheading(210)
t.forward(15)

t.penup()
t.goto(cx + 60, y_cut - 150)
t.setheading(-80)
t.pendown()
t.forward(70)
t.setheading(-30)
t.forward(15)

# --- mouth (black outline) ---
t.penup()
t.goto(cx, y_cut + 10)
t.pendown()
t.color("black")
t.begin_fill()
for i in range(361):
    x = 38 * math.cos(math.radians(i))
    y = 12 * math.sin(math.radians(i))
    t.goto(cx + x, y_cut + 15 + y)
t.end_fill()

# --- mouth (white fill) ---
t.penup()
t.goto(cx, y_cut + 10)
t.pendown()
t.color("#fffafa")
t.begin_fill()
for i in range(361):
    x = 30 * math.cos(math.radians(i))
    y = 6 * math.sin(math.radians(i))
    t.goto(cx + x, y_cut + 15 + y)
t.end_fill()



# --- mouth (white fill) ---
t.penup()
t.goto(cx, y_cut + 10)
t.pendown()
t.color("#fffafa")
t.begin_fill()
for i in range(361):
    x = 30 * math.cos(math.radians(i)) # to adjust the mouth width
    y = 6 * math.sin(math.radians(i)) # to adjust the mouths height 
    t.goto(cx + x, y_cut + 15 + y)
t.end_fill()

# --- eyes -----
def flat_eye(x, y, width=20, height=8, tilt=0):
    t.penup()
    t.goto(x, y)
    t.setheading(tilt)
    t.pendown()
    t.begin_fill()
    for angle in range(0, 361):
        # creates a flat oval
        px = width * math.cos(math.radians(angle))
        py = height * math.sin(math.radians(angle))

        # applies the tilt rotation
        rad = math.radians(tilt)
        x_rot = px * math.cos(rad) - py * math.sin(rad)
        y_rot = px * math.sin(rad) + py * math.cos(rad)

        t.goto(x + x_rot, y + y_rot)
    t.end_fill()

t.color("black") 
flat_eye(cx - 45, y_cut + 55, width=20, height=8, tilt= 15)
flat_eye(cx + 45, y_cut + 55, width=20, height=8, tilt= - 15)

# --- smaller top shell ---
t.color("#f9f6ee")
t.penup()
top_shell_center_y = y_cut + 160 # helps adjust the center of the shell
rx_top, ry_top = 110, 130 # adjust the height of the shell or the crown to either bring up or down
random.seed(5)

t.goto(cx - rx_top, top_shell_center_y)
t.begin_fill()
for i in range(21):
    frac = i / 20
    x = cx - rx_top + (rx_top * 2) * frac
    jag = random.randint(-10, 15)
    y = top_shell_center_y + jag - 30
    t.goto(x, y)
t.end_fill()

#left star eye 
def colored_star(x, y, rotation=0):
    size = 30
    turtle.penup()
    turtle.goto(x, y)  # Move to desired position
    turtle.setheading(rotation)
    turtle.pendown()

    turtle.pencolor("gold")
    turtle.width(4)
    angle = 120
    turtle.fillcolor("black")
    turtle.begin_fill()
    for side in range(5):
        turtle.forward(size)
        turtle.right(angle)
        turtle.forward(size)
        turtle.right(72 - angle)
    turtle.end_fill()

# Example: move it anywhere
colored_star(-80, 80, rotation=60)    # right side

#right eye star
def colored_star(x, y, rotation=0):
    size = 30
    turtle.penup()
    turtle.goto(x, y)  # Move to desired position
    turtle.setheading(rotation)  # rotates turtle before drawing
    turtle.pendown()

    turtle.pencolor("gold")
    turtle.width(4)
    angle = 120
    turtle.fillcolor("black")
    turtle.begin_fill()
    for side in range(5):
        turtle.forward(size)
        turtle.right(angle)
        turtle.forward(size)
        turtle.right(72 - angle)
    turtle.end_fill()
t.hideturtle()
# Rotation and movement of the star
colored_star(60, 80, rotation=60)

turtle.done()
t.hideturtle()
turtle.exitonclick()
