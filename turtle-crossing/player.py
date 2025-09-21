import turtle

STARTING_POSITION = (0, -300)
MOVE_DISTANCE = 15
FINISH_LINE_Y = 260


class Player(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.color('white')
        self.pu()
        self.shape('turtle')
        self.seth(90)
        self.setpos(STARTING_POSITION)
        self.shapesize(1.5,1.5)
        pass
    
    def move(self):
        self.fd(MOVE_DISTANCE)
        pass
    
    def check_finish(self):
        if self.ycor() > FINISH_LINE_Y:
            self.setpos(STARTING_POSITION)
            return True
        pass
    
    def reset(self):
        self.goto(STARTING_POSITION)