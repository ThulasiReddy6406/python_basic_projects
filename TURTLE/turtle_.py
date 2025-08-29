from turtle import Turtle,Screen
import random

timmy = Turtle()
timmy.shape("turtle")
timmy.color("blue")


def draw_shape(no_sides):
    for _ in range(no_sides):
        angle = 360/no_sides
        for _ in range(no_sides):
            timmy.forward(100)
            timmy.right(angle)

for shape_side_n in range(3,11):
   timmy.color(random.choice())
   draw_shape(shape_side_n)





s1 = Screen()
s1.exitonclick()

# import heroes
# for i in range(6):
#    print(heroes.gen())