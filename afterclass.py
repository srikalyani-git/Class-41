import turtle
turtle.Screen().bgcolor("orange")
sc = turtle.Screen()
sc.setup(400, 500)
t = turtle.Turtle()
t.color("red")
t.fillcolor("yellow")
t.begin_fill()
for i in range(2):
    t.forward(150)
    t.right(90)
    t.forward(100)
    t.right(90)
t.end_fill()
t.up()
t.color("blue")
t.right(90)
t.forward(200)

for i in range(3):
    t.right(120)
    t.forward(100)
