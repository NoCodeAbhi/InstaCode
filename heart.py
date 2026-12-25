import turtle

name = ""   # change this

t = turtle.Turtle()
screen = turtle.Screen()
screen.bgcolor("black")
t.color("red")
t.speed(3)
t.hideturtle()

t.begin_fill()
t.left(140)
t.forward(180)
t.circle(-90, 200)
t.left(120)
t.circle(-90, 200)
t.forward(180)
t.end_fill()

t.penup()
t.goto(0, 40)
t.color("white")
t.write(name, align="center", font=("Arial", 24, "bold"))

screen.mainloop()