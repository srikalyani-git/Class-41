import turtle
turtle.Screen().bgcolor("lightblue")
sc = turtle.Screen()
sc.setup(400, 400)
t = turtle.Turtle()
pos = t.position()
colors = ["red", "blue", "green", "orange", "purple"]

while True:
    for i in range(50):
        t.pencolor(colors[i % len(colors)])
        t.width(i/100 + 1)
        t.forward(i)
        t.left(59)
    t.right(239)
    for x in range(50,0,-1):
        t.pencolor("black")
        t.width(x/100 + 7)
        t.forward(x)
        t.right(59)


