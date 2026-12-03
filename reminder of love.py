
import turtle
import random
import math

# ==============================
# LOVE GARDEN - DELUXE EDITION
# ==============================

screen = turtle.Screen()
screen.setup(1000, 750)
screen.bgcolor("#10091f")
screen.title("a lil reminder of love")
screen.tracer(0)

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)

# Colors
PINK = "#ff4f91"
LIGHT_PINK = "#ffb6d9"
PURPLE = "#bd83ff"
GOLD = "#ffe2a8"
WHITE = "#fff0f7"
GREEN = "#398b68"

# ==============================
# HEART DRAWING
# ==============================

def heart(x, y, size, color):
    pen.penup()
    pen.goto(x, y)
    pen.setheading(0)
    pen.color(color)
    pen.fillcolor(color)
    pen.pendown()
    pen.begin_fill()

    for i in range(200):
        t = i * 2 * math.pi / 200

        hx = 16 * math.sin(t)**3
        hy = (13 * math.cos(t)
              - 5 * math.cos(2*t)
              - 2 * math.cos(3*t)
              - math.cos(4*t))

        if i == 0:
            pen.goto(x + hx * size / 32,
                     y + hy * size / 32)
        else:
            pen.goto(x + hx * size / 32,
                     y + hy * size / 32)

    pen.end_fill()
    pen.penup()

# ==============================
# FLOWER DRAWING
# ==============================

def flower(x, y, size, color):
    # Stem
    pen.penup()
    pen.goto(x, y)
    pen.setheading(270)
    pen.color(GREEN)
    pen.pensize(3)
    pen.pendown()
    pen.forward(size * 2)
    pen.penup()

    # Petals
    for i in range(8):
        angle = i * 45
        px = x + math.cos(math.radians(angle)) * size * 0.65
        py = y + math.sin(math.radians(angle)) * size * 0.65

        pen.goto(px, py)
        pen.dot(size * 0.8, color)

    # Center
    pen.goto(x, y)
    pen.dot(size * 0.55, GOLD)

    # Leaves
    pen.goto(x - size * 0.5, y - size)
    pen.dot(size * 0.55, GREEN)
    pen.goto(x + size * 0.5, y - size * 1.4)
    pen.dot(size * 0.55, GREEN)

# ==============================
# BACKGROUND STARS
# ==============================

stars = []

for i in range(90):
    stars.append((
        random.randint(-480, 480),
        random.randint(-350, 350),
        random.randint(2, 5)
    ))

def draw_stars():
    for x, y, size in stars:
        pen.penup()
        pen.goto(x, y)
        pen.dot(size, random.choice([
            "#ffffff", "#d9baff", "#ffb6d9"
        ]))

# ==============================
# FLOWER GARDEN
# ==============================

def draw_garden():
    colors = [
        "#ff77a8",
        "#ffb6d9",
        "#c49aff",
        "#fff0a8",
        "#ff659c"
    ]

    for x in range(-440, 460, 55):
        y = random.randint(-285, -245)
        flower(x, y, random.randint(12, 20),
               random.choice(colors))

# ==============================
# FLOATING HEARTS
# ==============================

particles = []

for i in range(22):
    particles.append({
        "x": random.randint(-450, 450),
        "y": random.randint(-200, 350),
        "size": random.randint(12, 25),
        "speed": random.uniform(0.7, 2),
        "color": random.choice([
            "#ff4f91", "#ff8cbd",
            "#bd83ff", "#ffb6d9"
        ])
    })

def draw_particles():
    for p in particles:
        heart(p["x"], p["y"],
              p["size"], p["color"])

        p["y"] += p["speed"]
        p["x"] += math.sin(p["y"] / 35) * 0.7

        if p["y"] > 380:
            p["y"] = -370
            p["x"] = random.randint(-450, 450)

# ==============================
# TEXT
# ==============================

def write_text(x, y, message, size, color, style="normal"):
    pen.penup()
    pen.goto(x, y)
    pen.color(color)
    pen.write(
        message,
        align="center",
        font=("Georgia", size, style)
    )

# ==============================
# MAIN ANIMATION
# ==============================

frame = 0

def animate():
    global frame

    pen.clear()

    # Background
    draw_stars()

    # Main title
    write_text(
        0, 305,
        "to my BELOVED, my world, my home and my safe place..",
        23, GOLD, "bold"
    )

    write_text(
        0, 270,
        "ik u love flowers, i coudn't give u one, so i made them, just for u 🌸",
        13, LIGHT_PINK, "italic"
    )

    # Pulsating heart
    pulse = 105 + 7 * math.sin(frame * 0.09)

    heart(-pulse * 0.5, 45, pulse, PINK)

    # Decorative small hearts
    heart(-160, 115, 28, PURPLE)
    heart(160, 115, 28, LIGHT_PINK)

    # Romantic message
    write_text(
        0, -100,
        "love u BABYYYY❤❤❤❤",
        20, PINK, "italic"
    )

    write_text(
        0, -140,
        "ur eyes make me bloom, ur voice makes me smile, everyday is a second change to make us better..",
        13, LIGHT_PINK, "normal"
    )

    write_text(
        0, -160,
        "i'm sorry if i've been a little selfish, indeffirent, almost made u hate me, i promised u to be a better person for you, as well, i wanna see u get better everyday ❤",
        13, LIGHT_PINK, "normal"
    )
    
    write_text(
        0, -180,
        "nhbk taarf ely ena nhbk brcha, more than everything, hata ki naaml reaction khayba khtr nghir aalik wle mnhbch fik wle nhbkch taaml akk",
        13, LIGHT_PINK, "normal"
    )
    
    write_text(
        0, -200,
        "rabi ykhalik lya ye ruhy w nchlh dima frhanin maa baadhna w nchlh hkeytna tekml bl 3ers, naarf s3iba ama mch impossible, bch nouslo nchlh... ",
        13, LIGHT_PINK, "normal"
    )
    # Floating particles
    draw_particles()

    # Garden
    draw_garden()

    # Bottom decoration
    write_text(
        0, -345,
        "MADE WITH LOVE ♥",
        12, GOLD, "bold"
    )

    frame += 1

    screen.update()
    screen.ontimer(animate, 45)


animate()
turtle.done()
