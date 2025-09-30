from pico2d import *
import random

from sdl2.examples.pong import Ball


# Game object class here
class Grass:
    def __init__(self):
        self.image = load_image('grass.png')
    def draw(self):
        self.image.draw(400, 30)
    def update(self): pass


class Boy:
    def __init__(self):
        self.x, self.y = random.randint(100,700), 90
        self.frame = random.randint(0,7)
        self.image = load_image('run_animation.png')
    def update(self):
        self.frame = (self.frame + 1) % 8
        self.x += 5
    def draw(self):
        self.image.clip_draw(self.frame*100, 0, 100, 100, self.x, self.y)

class Ball:
    def __init__(self):
        self.x, self.y, self.vy = random.randint(100, 700), 599, 0
        if random.randint(-100,100) > 0:
            self.image = load_image('ball21x21.png')
            self.balltype = 0
        else:
            self.image = load_image('ball41x41.png')
            self.balltype = 1
    def update(self):
        if self.balltype == 0:
            if self.y<75:
                self.y=75
                self.vy=0
            else:
                self.y += self.vy
                self.vy = 0.99 * self.vy - 0.1
        elif self.balltype == 1:
            if self.y<95:
                self.y=95
                self.vy=0
            else:
                self.y += self.vy
                self.vy = 0.99 * self.vy - 0.1
    def draw(self):
        self.image.draw(self.x-10*(1+self.balltype),self.y-10*(1+self.balltype))


def handle_events():
    global running
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running = False

def reset_world():
    global running
    global world
    running = True
    world = []

    grass = Grass()
    team = [Boy() for i in range(10)]
    balls= [Ball() for i in range(20)]
    world.append(grass)
    world+=team
    world+=balls
def update_world():
    for o in world:
        o.update()
def render_world():
    clear_canvas()
    for o in world:
        o.draw()
    update_canvas()

open_canvas()
reset_world()
while running:
    handle_events()
    update_world()
    render_world()
    delay(0.05)
close_canvas()

