import turtle
# tsc(Turtle Screen Control)
tsc = turtle.Screen()
tsc.setup(500, 500)
tsc.bgcolor("dark blue")
tsc.title("White Square on a Dark Blue Background")

# tpc(Turtle Pen Control)
tpc = turtle.Turtle()
tpc.speed(2)
tpc.color("white")

tpc.begin_fill()
tpc.penup()

tpc.goto(-250, 250)
tpc.pendown()
for i in range(5):
    tpc.forward(100)
    tpc.right(90)
tpc.penup()

tpc.goto(-50, 250)
tpc.pendown()
for i in range(5):
    tpc.forward(100)
    tpc.right(90)
tpc.penup()

tpc.goto(50, 250)
tpc.pendown()
for i in range(5):
    tpc.forward(100)
    tpc.right(90)
tpc.penup()

tpc.goto(150, 250)
tpc.pendown()
for i in range(5):
    tpc.forward(100)
    tpc.right(90)
tpc.penup()

tpc.end_fill()
turtle.done()