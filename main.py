import random
import turtle as trtl

# setup
screen=trtl.Screen()
screen.setup(width=900,height=900)
scissors_image="scissors.gif"
rock_image="rock.gif"
paper_image= "paper.gif"
screen.addshape(scissors_image)
screen.addshape(rock_image)
screen.addshape(paper_image)
user_input=None
computer_input=None

# variables
default_turtle=trtl.Turtle()
scissors_turtle = trtl.Turtle()
rock_turtle = trtl.Turtle()
paper_turtle=trtl.Turtle()
scissors_turtle.shape(scissors_image)
rock_turtle.shape(rock_image)
paper_turtle.shape(paper_image)

# game start
default_turtle.penup()
default_turtle.hideturtle()
default_turtle.goto(-240,200)
default_turtle.write("Welcome to rock paper scissors",font=("Arial",20,"bold"))
default_turtle.goto(-200,100)
default_turtle.write("Choose an option",font=("Arial",40,"bold"))
scissors_turtle.penup()
rock_turtle.penup()
paper_turtle.penup()
scissors_turtle.goto(-200,-200)
rock_turtle.goto(0,-200)
paper_turtle.goto(200,-200)

# computer stores what user clicked
def scissors_clicked(x,y):
    global user_input
    user_input=0
    print("scissors")
    determine_winner()
def rock_clicked(x,y):
    global user_input
    user_input=1
    print("rock")
    determine_winner()
def paper_clicked(x,y):
    global user_input
    user_input=2
    print("paper")
    determine_winner()

# run user clicked functions
scissors_turtle.onclick(scissors_clicked)
rock_turtle.onclick(rock_clicked)
paper_turtle.onclick(paper_clicked)

# hovering
def check_hover(event):
    mouse_x = event.x - 450
    mouse_y = 450 - event.y

    # rock hover
    if rock_turtle.distance(mouse_x, mouse_y) < 60:
        rock_turtle.sety(-180)
    else:
        rock_turtle.sety(-200) 

    # paper hover
    if paper_turtle.distance(mouse_x, mouse_y) < 60:
        paper_turtle.sety(-180) 
    else:
        paper_turtle.sety(-200) 

    # scissors hover
    if scissors_turtle.distance(mouse_x, mouse_y) < 60:
        scissors_turtle.sety(-180)
    else:
        scissors_turtle.sety(-200)

# if statements for which one wins
def determine_winner():
    default_turtle.clear()

    # computer chooses one
    computer_input=random.randint(0,2)
    default_turtle.goto(-200,100)

    if user_input==0 and computer_input==1:
        default_turtle.write("Computer chose rock, computer wins.",font=("Arial",20,"bold"))
    elif user_input==0 and computer_input==0:
        default_turtle.write("Computer chose scissors, it's a tie.",font=("Arial",20,"bold"))
    if user_input==0 and computer_input==2:
        default_turtle.write("Computer chose paper, you win!",font=("Arial",20,"bold"))

    if user_input==1 and computer_input==1:
        default_turtle.write("Computer chose rock, it's a tie.",font=("Arial",20,"bold"))
    elif user_input==1 and computer_input==0:
        default_turtle.write("Computer chose scissors, you win!.",font=("Arial",20,"bold"))
    if user_input==1 and computer_input==2:
        default_turtle.write("Computer chose paper, computer wins.",font=("Arial",20,"bold"))

    if user_input==2 and computer_input==1:
        default_turtle.write("Computer chose rock, you win!",font=("Arial",20,"bold"))
    elif user_input==2 and computer_input==0:
        default_turtle.write("Computer chose scissors, computer wins.",font=("Arial",20,"bold"))
    if user_input==2 and computer_input==2:
        default_turtle.write("Computer chose paper, it's a tie.",font=("Arial",20,"bold"))


screen.getcanvas().bind('<Motion>', check_hover)
screen.mainloop()