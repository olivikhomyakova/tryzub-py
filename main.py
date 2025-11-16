import turtle
import random
import math

# Кольори трипільської кераміки
TRYPIL_COLORS = ["#8B4513", "#D2691E", "#A0522D", "#CD853F", "#F4A460"]

def draw_spiral(t, radius, turns=3):
    for i in range(turns * 36):
        angle = i * 10
        r = radius * (i / (turns * 36))
        x = r * math.cos(math.radians(angle))
        y = r * math.sin(math.radians(angle))
        t.goto(x, y)

def draw_wave(t, width, amplitude=15):
    steps = 50
    for i in range(steps + 1):
        x = width * i / steps
        y = amplitude * math.sin(4 * math.pi * i / steps)
        t.goto(t.xcor() + width/steps, t.ycor() + y)

def draw_sun(t, radius=20):
    t.penup()
    t.goto(0, -radius)
    t.pendown()
    t.color(random.choice(TRYPIL_COLORS))
    t.begin_fill()
    t.circle(radius)
    t.end_fill()
    for _ in range(12):
        t.penup()
        t.goto(0, 0)
        t.setheading(_ * 30)
        t.forward(radius)
        t.pendown()
        t.forward(15)

def draw_trypil_ornament(width=600, height=400):
    screen = turtle.Screen()
    screen.setup(width + 50, height + 100)
    screen.bgcolor("#FFF9E6")
    screen.title("Трипільська кераміка")
    
    t = turtle.Turtle()
    t.speed(0)
    t.width(2)
    
    # Верхня смуга
    t.penup()
    t.goto(-width//2, height//2 - 50)
    t.pendown()
    t.color("#8B4513")
    for _ in range(3):
        draw_wave(t, width)
        t.penup()
        t.goto(-width//2, t.ycor() - 30)
        t.pendown()
    
    # Центральний символ
    t.penup()
    t.goto(0, 50)
    t.pendown()
    draw_sun(t)
    
    # Спіралі
    t.penup()
    t.goto(-150, -50)
    t.pendown()
    t.color(random.choice(TRYPIL_COLORS))
    draw_spiral(t, 80)
    
    t.penup()
    t.goto(150, -50)
    t.setheading(180)
    t.pendown()
    draw_spiral(t, 80)
    
    # Підпис
    t.penup()
    t.goto(0, -height//2 + 30)
    t.color("#8B4513")
    t.write("Трипільська культура", align="center", font=("Arial", 16, "bold"))
    
    screen.exitonclick()

def main():
    print("Генератор трипільського орнаменту")
    draw_trypil_ornament()

if __name__ == "__main__":
    main()
