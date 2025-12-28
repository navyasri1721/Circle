import turtle
import random
screen = turtle.Screen()
screen.title("Click the Moving Circle Game!")
screen.bgcolor("lightblue")
screen.setup(width=600, height=600)
circle = turtle.Turtle()
circle.shape("circle")
circle.color("red")
circle.penup()
circle.speed(0)
score = 0
moves_left = 30  
score_display = turtle.Turtle()
score_display.hideturtle()
score_display.penup()
score_display.goto(0, 260)
score_display.write("Score: 0", align="center", font=("Arial", 20, "bold"))
def circle_clicked(x, y):
    global score
    score += 1
    score_display.clear()
    score_display.write(f"Score: {score}", align="center", font=("Arial", 20, "bold"))
def move_circle():
    global moves_left
    if moves_left > 0:
        x = random.randint(-250, 250)
        y = random.randint(-250, 250)
        circle.goto(x, y)
        moves_left -= 1
        screen.ontimer(move_circle, 1000)  
        end_game()
def end_game():
    circle.hideturtle()
    score_display.goto(0, 0)
    score_display.write(f"Game Over!\nFinal Score: {score}", align="center", font=("Arial", 24, "bold"))
circle.onclick(circle_clicked)
move_circle()
turtle.done()