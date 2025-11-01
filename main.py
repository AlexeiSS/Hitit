from turtle import *
from random import *

hideturtle()
penup()


class Sprite(Turtle):
    def __init__(self, x, y, step, shape, c):
        super().__init__()
        self.penup()
        self.goto(x, y)
        self.speed(0)
        self.shape(shape)
        self.color(c)
        self.step = step


class Player(Sprite):
    def __init__(self):
        super().__init__(0, -200, 10, 'circle', 'orange')
        self.scr = self.getscreen()
        self.scr.listen()
        self.scr.onkey(self.move_up, 'Up')
        self.scr.onkey(self.move_down, 'Down')
        self.scr.onkey(self.move_right, 'Right')
        self.scr.onkey(self.move_left, 'Left')
        self.lives = 3
        self.score = 0
        self.score_win = 3

    def start(self):
        self.goto(0, -200)

    def move_up(self):
        self.goto(self.xcor(), self.ycor() + self.step)

    def move_down(self):
        self.goto(self.xcor(), self.ycor() - self.step)

    def move_right(self):
        self.goto(self.xcor() + self.step, self.ycor())

    def move_left(self):
        self.goto(self.xcor() - self.step, self.ycor())

    def hit(self, enemy):
        return self.distance(enemy.xcor(), enemy.ycor()) < 30


class Target(Sprite):
    def __init__(self):
        super().__init__(0, 200, 5, 'triangle', 'green')
        self.left(90)
        self.start()

    def start(self):
        self.goto(randint(-190, 190), randint(160, 200))


class Enenmy(Sprite):
    def __init__(self):
        self.x_start = randint(-200, 200)
        self.y_start = randint(-170, 200)
        self.x_end = randint(-200, 200)
        self.y_end = randint(-200, 200)
        super().__init__(self.x_start, self.y_start, 20, 'square', 'red')
        self.setheading(self.towards(self.x_end, self.y_end))

    def move(self):
        self.forward(self.step)
        if self.distance(self.x_end, self.y_end) < self.step:
            self.x_end = randint(-200, 200)
            self.y_end = randint(-170, 200)
            self.setheading(self.towards(self.x_end, self.y_end))


font1 = ('Arial', 40, 'bold')

player = Player()
target = Target()
enemy_0 = Enenmy()
enemy_1 = Enenmy()
enemy_2 = Enenmy()

is_run = True

while is_run:
    enemy_0.move()
    enemy_1.move()
    enemy_2.move()

    if player.hit(target):
        player.score += 1
        player.start()
        target.start()
    kill = player.hit(enemy_0)
    kill |= player.hit(enemy_1)
    kill |= player.hit(enemy_2)
    if kill:
        player.start()
        target.start()
        player.lives -= 1

    if player.lives == 0 or player.score == player.score_win:
        is_run = False

enemy_0.hideturtle()
enemy_1.hideturtle()
enemy_2.hideturtle()
player.hideturtle()
target.hideturtle()

if player.lives == 0:
    goto(-170, 20)
    color('red')
    write('Вы проиграли', font=font1)
else:
    goto(-80, 20)
    color('green')
    write('Победа', font=font1)

exitonclick()