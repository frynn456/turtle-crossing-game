import turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "pink"]
STARTING_MOVE_DISTANCE = 2.5
MOVE_INCREMENT = .5


class CarManager():
    def __init__(self):
        super().__init__()
        self.move_dist = STARTING_MOVE_DISTANCE
        self.cars = []
        
    def create(self):
        car = turtle.Turtle('square')
        car.pu()
        car.color(random.choice(COLORS))
        car.goto(301,random.randint(-250,240))
        car.seth(180)
        car.shapesize(1,1.6)
        self.cars.append(car)
    
    def move_cars(self):
        for car in self.cars:
            car.fd(self.move_dist)
            if car.xcor() < -300:
                car.hideturtle()
                del car
    
    def speed_up(self):
        self.move_dist += MOVE_INCREMENT
    
    def check_crash(self, obj):
        for car in self.cars:
            if car.distance(obj) < 28:
                return True
    
    def reset(self):
        self.move_dist = STARTING_MOVE_DISTANCE
        for car in self.cars:
            car.teleport(1000,1000)
            car.hideturtle()
        self.cars.clear()
