from turtle import Turtle


class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.goto(0, 0)
        self.x_move = 5  # Initial x movement speed
        self.y_move = 5  # Initial y movement speed
        self.move_speed = 0.03  # Controls ball speed

    def move(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)

    def bounce_wall(self):
        self.y_move *= -1  # Reverse vertical direction

    def bounce_paddle(self):
        self.x_move *= -1  # Reverse horizontal direction
        self.move_speed *= 0.9  # Increase speed after paddle hit

    def reset_position(self):
        self.goto(0, 0)
        self.move_speed = 0.03
        self.bounce_paddle()  # Change direction after reset