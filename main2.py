import random
import turtle as trtl


# --- Setup ---
screen = trtl.Screen()
screen.setup(width=900, height=900)
screen.tracer(0) # Turns off animation for smoother updates


# Load images (ensure these exist in your folder!)
scissors_image = "scissors.gif"
rock_image = "rock.gif"
paper_image = "paper.gif"
screen.addshape(scissors_image)
screen.addshape(rock_image)
screen.addshape(paper_image)


# Variables
user_input = None
user_score = 0
computer_score = 0
timer = 30  # Change to 5 for testing
game_active = True


# Turtles
default_turtle = trtl.Turtle()
score_turtle = trtl.Turtle()
timer_turtle = trtl.Turtle()
scissors_turtle = trtl.Turtle()
rock_turtle = trtl.Turtle()
paper_turtle = trtl.Turtle()


# Setup Turtles Initial State
turtles = [default_turtle, score_turtle, timer_turtle, scissors_turtle, rock_turtle, paper_turtle]
for t in turtles:
    t.penup()
    t.hideturtle()


scissors_turtle.shape(scissors_image)
rock_turtle.shape(rock_image)
paper_turtle.shape(paper_image)


scissors_turtle.goto(-200, -200)
rock_turtle.goto(0, -200)
paper_turtle.goto(200, -200)


scissors_turtle.showturtle()
rock_turtle.showturtle()
paper_turtle.showturtle()


score_turtle.goto(0, 350)
timer_turtle.goto(0, 310)


# --- Functions ---


def update_score_display():
    score_turtle.clear()
    score_turtle.write(f"Player: {user_score}  |  Computer: {computer_score}",
                       align="center", font=("Arial", 24, "bold"))
    screen.update()


def announce_overall_winner():
    default_turtle.clear()
    default_turtle.goto(0, 0)
   
    if user_score > computer_score:
        result = f"GAME OVER: You Win Overall!\n{user_score} to {computer_score}"
    elif computer_score > user_score:
        result = f"GAME OVER: Computer Wins Overall!\n{computer_score} to {user_score}"
    else:
        result = f"GAME OVER: It's a Tie Overall!\n{user_score} each"
   
    default_turtle.write(result, align="center", font=("Arial", 30, "bold"))
   
    # Hide game pieces
    scissors_turtle.hideturtle()
    rock_turtle.hideturtle()
    paper_turtle.hideturtle()
    screen.update()


def update_timer():
    global timer, game_active
    if timer > 0:
        timer_turtle.clear()
        timer_turtle.write(f"Time Left: {timer}s", align="center", font=("Arial", 18, "bold"))
        timer -= 1
        screen.update()
        screen.ontimer(update_timer, 1000)
    else:
        game_active = False
        timer_turtle.clear()
        timer_turtle.write("TIME'S UP!", align="center", font=("Arial", 18, "bold"))
        announce_overall_winner()


def determine_winner():
    global user_score, computer_score
    if not game_active: return
   
    default_turtle.clear()
    computer_input = random.randint(0, 2)
    default_turtle.goto(0, 100)


    # Logic: 0=Scissors, 1=Rock, 2=Paper
    if user_input == computer_input:
        msg = "Round Tie!"
    elif (user_input == 0 and computer_input == 2) or \
         (user_input == 1 and computer_input == 0) or \
         (user_input == 2 and computer_input == 1):
        msg = "You win the round!"
        user_score += 1
    else:
        msg = "Computer wins the round!"
        computer_score += 1


    default_turtle.write(msg, align="center", font=("Arial", 20, "bold"))
    update_score_display()


# --- Input Handlers ---
def scissors_clicked(x, y):
    global user_input
    user_input = 0
    determine_winner()


def rock_clicked(x, y):
    global user_input
    user_input = 1
    determine_winner()


def paper_clicked(x, y):
    global user_input
    user_input = 2
    determine_winner()


scissors_turtle.onclick(scissors_clicked)
rock_turtle.onclick(rock_clicked)
paper_turtle.onclick(paper_clicked)


def check_hover(event):
    if not game_active: return
    # Adjust for screen center
    mouse_x = event.x - 450
    mouse_y = 450 - event.y
   
    for t in [rock_turtle, paper_turtle, scissors_turtle]:
        if t.distance(mouse_x, mouse_y) < 70:
            t.sety(-180)
        else:
            t.sety(-200)
    screen.update()


# --- Start Game ---
default_turtle.goto(0, 200)
default_turtle.write("Welcome to Rock Paper Scissors", align="center", font=("Arial", 20, "bold"))


update_score_display()
update_timer()


screen.getcanvas().bind('<Motion>', check_hover)
screen.update()
screen.mainloop()
