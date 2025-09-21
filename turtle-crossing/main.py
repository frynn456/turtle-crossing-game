import turtle
from time import sleep
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard
from highscore import HighScore

screen = turtle.Screen()
screen.setup(600,700)
screen.bgcolor('black')

ghost = turtle.Turtle(visible=False)
ghost.color('white')
ghost.teleport(-300,-270)
ghost.fd(600)
ghost.teleport(-300,270)
ghost.fd(600)

screen.tracer(0)
player = Player()
scoreboard = Scoreboard()
hscoreboard = HighScore()
score_file = open(r'turtle-crossing\highscore.txt')
hscoreboard.set_score(int(score_file.read()))
score_file.close()
car = CarManager()

screen.listen()
screen.onkey(player.move, 'Up')


iteration = 1
frequency = 25
while True:
    sleep(.01)
    if iteration % frequency == 0:
        car.create()
        iteration = 0
    iteration += 1
    car.move_cars()
    if player.check_finish():
        scoreboard.increment_score()
        car.speed_up()
        frequency -= 3
    if car.check_crash(player):
        scoreboard.show_lost()
        if scoreboard.score>hscoreboard.score:
            hscoreboard.set_score(scoreboard.score)
            score_file = open(r'turtle-crossing\highscore.txt', 'w')
            score_file.write(str(hscoreboard.score))
            score_file.close()
        screen.update()
        car.reset()
        player.reset()
        scoreboard.reset()
        sleep(1.5)
    screen.update()
