from turtle import Turtle,Screen
import random


is_race_on = False
screen = Screen()
screen.setup(width=500,height=400)
user_bet = screen.textinput(title = " MAKE YOUR BET ?",prompt ="Which turtle will win the race? Enter a colour: ")
colours = ["red","orange","yellow","green","blue","violet"]
y_position = [-70,-40,-10,20,50,80]
all_turtles = []
for turtle_index in range(0,6):
    tim = Turtle(shape = "turtle")
    tim.penup()
    tim.color(colours[turtle_index])
    tim.goto(x=-220,y=y_position[turtle_index])
    all_turtles.append(tim)

if user_bet:
    is_race_on = True
while is_race_on:
    for turtle in all_turtles:
       if turtle.xcor()>230:
           winning_colour = turtle.pencolor()
           if winning_colour == user_bet:
               print({winning_colour})
           else:
                print("you lose !!")


       rand_distance=random.randint(0,10)
       turtle.forward(rand_distance)
screen.exitonclick()