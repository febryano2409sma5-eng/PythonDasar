import turtle as t
import colorsys as cs
def fibonacci_tree(n, length):
    if n == 0:
        return
    t.forward(length)
    t.left(30)
    fibonacci_tree(n-1, length * 0.7)
    t.right(60)
    fibonacci_tree(n-1, length * 0.7)
    t.left(30)
    t.backward(length)

t.penup()
t.goto(0, -350)
t.setheading(90)
t.pendown()
t.color("brown")
fibonacci_tree(7, 80)