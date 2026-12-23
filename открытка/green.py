import turtle
# --- Настройки экрана ---
t = turtle.Turtle()
t.speed(0)
t.hideturtle()
screen = turtle.Screen()
screen.bgcolor("lightblue")
screen.setup(width=800, height=700)


# =====================================================
# ПАРА 1 — СОЛНЫШКО
# =====================================================


RAYS_COUNT = 16
RAYS_LENGTH = 90
SUN_RADIUS= 60
RAY_COLOR = "orange"
SUN_COLOR= "yellow"
RAY_WIDTH =  6
RAYS_X = 300
RAYS_Y = 250
SUN_X = 270
SUN_Y= 190


t.color(RAY_COLOR)
t.width(RAY_WIDTH)
for i in range(RAYS_COUNT):
    t.penup()
    t.goto(SUN_X, SUN_Y)
    t.setheading(i * 22.5)
    t.forward(RAYS_LENGTH)


t.width(1)
t.penup()
t.goto(SUN_X,SUN_Y)
t.pendown()
t.color(SUN_COLOR)
t.begin_fill()
t.circle(SUN_RADIUS)
t.end_fill()



# =====================================================
# ПАРА 2 — ОБЛАКО
# =====================================================

CLOUD_COLOR= "white"
coords = [
    (100, 280, 40),
    (70, 290, 30),
    (130, 290, 30),
    (50, 270, 25),
    (150, 270, 25),
    (100, 260, 35)
]
t.color(CLOUD_COLOR)
for circle_x , circle_y, radius in coords:
    t.penup()
    t.goto(circle_x, circle_y - radius)
    t.pendown()
    t.begin_fill()
    t.circle(SUN_RADIUS)
    t.end_fill()

# =====================================================
# ПАРА 3 — ЦВЕТОК
# =====================================================
STEM_LENGTH = 120
STEM_WIDTH = 4
STEM_COLOR = "darkgreen"
PETAL_COUNT = 8
PETAL_RADIUS = 30
PETAL_COLOR = "pink"
CENTER_RADIUS = 20
CENTER_COLOR = "yellow"
FLOWER_X = 0
FLOWER_Y = -180
STEM_Y = -300
t.color(STEM_COLOR)
t.width(STEM_WIDTH)
move(FLOWER_X, STEM_Y)
t.setheading(90)
t.forward(STEM_LENGTH)

t.width(1)
t.color(PETAL_COLOR)
for i in range(PETAL_COUNT):
    move(FLOWER_X,FLOWER_Y)
    t.goto(0, -180)
    t.setheading(i * 45)
    t.begin_fill()
    t.circle(PETAL_RADIUS, 180)
    t.circle(PETAL_RADIUS, 180)
    t.end_fill()
t.setheading(0)
draw(FLOWER_X,FLOWER_Y,CENTER_RADIUS,CENTER_COLOR)




# =====================================================
# ПАРА 4 — СЕРДЕЧКО И НАДПИСЬ
# =====================================================
HEART_COLOR = "red"
HEART_SIZE = 62
HEART_CIRCLE = 35
MAIN_TEXT = "С 8 Марта!"
MAIN_FONT_SIZE = 36
MAIN_COLOR = "purple"
SUB_TEXT = "Дорогие женщины!"
SUB_FONT_SIZE = 20
SUB_COLOR = "deeppink"
BOTTOM_TEXT = "Пусть каждый день будет ярким!"
BOTTOM_FONT_SIZE = 14
BOTTOM_COLOR = "blue"
FONT_NAME = "Arial"

def draw_text(y, text, color, size, style):
    move(0, y)
    t.color(color)
    t.write(text, align="center", font=(FONT_NAME, size, style))


move(-300, 50)
t.color(HEART_COLOR)
t.begin_fill()
t.setheading(140)
t.forward(HEART_SIZE)
t.circle(-HEART_CIRCLE, 200)
t.setheading(60)
t.circle(-HEART_CIRCLE, 200)
t.forward(HEART_SIZE)
t.end_fill()

draw_text(15, MAIN_TEXT, MAIN_COLOR, MAIN_FONT_SIZE, "bold")
draw_text(-15, SUB_TEXT, SUB_COLOR, SUB_FONT_SIZE, "italic")
draw_text(-40, BOTTOM_TEXT, BOTTOM_COLOR, BOTTOM_FONT_SIZE, "normal")

# =====================================================
# ПАРА 5 — Трава
# =====================================================

GRASS_COLOR = "green"
BLADE_COUNT = 12
START_X = -300
START_Y = -300
STEP_X = 25
BASE_HEIGHT = 70
BASE_ANGLE = 75

t.color(GRASS_COLOR)
for i in range(BLADE_COUNT):
    move(START_X + i * STEP_X, START_Y)
    direction = 1 if i % 2 == 0 else -1
    t.setheading(BASE_ANGLE + (i % 5) * 10)
    t.width(3 - (i % 2))
    height = BASE_HEIGHT + (i % 30)
    for j in range(int(height / 10)):
        t.forward(10)
        t.left(5 * direction)

turtle.done()
