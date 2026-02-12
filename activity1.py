import turtle
turtle.Screen().bgcolor("beige")

sc = turtle.Screen()
sc.setup(400, 400)

turtle.title("Welcome to the Turtle window")
board = turtle.Turtle()
for i in range(4):
    board.forward(100)
    board.left(90)
    i = i + 1
