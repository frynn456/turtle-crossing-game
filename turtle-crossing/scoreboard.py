import turtle

class Scoreboard(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.pu()
        self.hideturtle()
        self.pencolor("white")
        self.goto(-150,280)
        self.update()
        
    def increment_score(self):
        self.clear()
        self.score += 1
        self.update()
        
    def update(self):
        self.write(f"Score: {self.score}", False, 'center', ('Calibri', 24, 'normal'))
        
    def show_lost(self):
        self.teleport(0,-15)
        self.write("Game over.", False, 'center', ('Arial', 30, 'normal'))
    
    def reset(self):
        self.clear()
        self.score = 0
        self.teleport(-150,280)    
        self.update()   