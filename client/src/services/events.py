from pygame import event, QUIT, KEYDOWN, KEYUP, K_w, K_a, K_s, K_d, K_SPACE, K_LSHIFT, MOUSEBUTTONDOWN, MOUSEBUTTONUP, MOUSEWHEEL
from pygame.mouse import get_pos as mouse_pos
import time

class Event:
    def __init__(self, screen):
        self.screen = screen
        self.quit_event = lambda : None
        self.r = {
            "timestamp": 0,
            "keyboard": {
                "up": 0,
                "down": 0,
                "left": 0,
                "right": 0,
                "shift": 0,
                "space": 0
            },
            "mouse": {
                "pos": (0, 0),
                "left": 0,
                "right": 0,
                "wheel": 0,
                "scroll": 0
            }
        }
    
    def get(self, dt):
        self.r["dt"] = dt / 1000
        self.r["mouse"]["pos"] = mouse_pos()
        for e in event.get():
            if e.type == QUIT:
                self.quit_event()
            if e.type == KEYDOWN:
                if e.key == K_w:
                    self.r["keyboard"]["up"] = 1
                if e.key == K_a:
                    self.r["keyboard"]["left"] = 1
                if e.key == K_s:
                    self.r["keyboard"]["down"] = 1
                if e.key == K_d:
                    self.r["keyboard"]["right"] = 1
                if e.key == K_SPACE:
                    self.r["keyboard"]["space"] = 1
                if e.key == K_LSHIFT:
                    self.r["keyboard"]["shift"] = 1
            if e.type == KEYUP:
                if e.key == K_w:
                    self.r["keyboard"]["up"] = 0
                if e.key == K_a:
                    self.r["keyboard"]["left"] = 0
                if e.key == K_s:
                    self.r["keyboard"]["down"] = 0
                if e.key == K_d:
                    self.r["keyboard"]["right"] = 0
                if e.key == K_SPACE:
                    self.r["keyboard"]["space"] = 0
                if e.key == K_LSHIFT:
                    self.r["keyboard"]["shift"] = 0
            if e.type == MOUSEBUTTONDOWN:
                if e.button == 1:
                    self.r["mouse"]["left"] = 1
                if e.button == 2:
                    self.r["mouse"]["wheel"] = 1
                if e.button == 3:
                    self.r["mouse"]["right"] = 1
            if e.type == MOUSEBUTTONUP:
                if e.button == 1:
                    self.r["mouse"]["left"] = 0
                if e.button == 2:
                    self.r["mouse"]["wheel"] = 0
                if e.button == 3:
                    self.r["mouse"]["right"] = 0
            if e.type == MOUSEWHEEL:
                self.r["mouse"]["scroll"] = e.y
        return self.r