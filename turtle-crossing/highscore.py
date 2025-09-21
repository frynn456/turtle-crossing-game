import turtle

class HighScore(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.pu()
        self.hideturtle()
        self.pencolor("white")
        self.goto(150,280)
        self.update()
        
    def set_score(self, num):
        self.clear()
        self.score = num
        self.update()
        
    def update(self):
        self.write(f"High Score: {self.score}", False, 'center', ('Calibri', 24, 'normal'))