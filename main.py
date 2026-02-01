# Pong Game - Main game controller
import turtle
import time
from paddle import Paddle
from ball import Ball
from scoreboard import ScoreBoard

# Create scoreboard object to track scores
scoreboard = ScoreBoard()

# Create and setup the game window
screen = turtle.Screen()
screen.bgcolor("black")  # Set background to black
screen.setup(width=900, height=750)  # Set window size
screen.title("Pong")  # Set window title
screen.tracer(0)  # Turn off automatic screen updates for smooth animation

# Create game objects
ball = Ball()  # Create the ball
left_paddle = Paddle((-440, 0))  # Create left paddle at x=-440, y=0
right_paddle = Paddle((430, 0))   # Create right paddle at x=430, y=0

# Set up keyboard controls for paddles
screen.listen()  # Listen for keyboard input
screen.onkey(left_paddle.up, "q")    # Q key moves left paddle up
screen.onkey(left_paddle.down, "a")  # A key moves left paddle down
screen.onkey(right_paddle.up, "Up")      # Up arrow moves right paddle up
screen.onkey(right_paddle.down, "Down")  # Down arrow moves right paddle down

# Main game loop
game_is_on = True
while game_is_on:
    time.sleep(ball.move_speed)  # Control game speed using ball's speed
    screen.update()  # Update screen manually (since tracer is off)
    ball.move()  # Move the ball

    # Detect collision with top and bottom walls
    # If ball hits top (y > 360) or bottom (y < -360) wall
    if ball.ycor() > 360 or ball.ycor() < -360:
        ball.bounce_wall()  # Make ball bounce off wall

    # Detect collision with paddles
    # Check if ball hits right paddle (x > 410 and distance < 50)
    # OR if ball hits left paddle (x < -420 and distance < 50)
    if (ball.distance(right_paddle) < 50 and ball.xcor() > 410) or \
            (ball.distance(left_paddle) < 50 and ball.xcor() < -420):
        ball.bounce_paddle()  # Make ball bounce off paddle

    # Detect when ball goes out of bounds on right side
    # If ball passes right paddle (x > 450), left player scores
    if ball.xcor() > 450:
        ball.reset_position()  # Reset ball to center
        scoreboard.increase_score(1)  # Player 1 (left) scores

    # Detect when ball goes out of bounds on left side
    # If ball passes left paddle (x < -450), right player scores
    if ball.xcor() < -450:
        ball.reset_position()  # Reset ball to center
        scoreboard.increase_score(2)  # Player 2 (right) scores

# Keep window open until user clicks
screen.exitonclick()