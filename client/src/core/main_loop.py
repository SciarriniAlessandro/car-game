from src.services import Event
from src.services import Window
from src.services import SceneManager

import sys


class MainLoop:
    
    window = Window("Car Game")
    event = Event(window)

    def __init__(self):
        self.event.quit_event = self.quit
        self.scene_manager = SceneManager(self.window.renderer)
        
        self.running = True
    
    def quit(self):
        self.running = False

    def run(self):
        self.event.quit_event = self.quit
        while self.running:
            dt = self.window.update_frame()
            e = self.event.get(dt)
            
            self.scene_manager.event_handler(e)
            self.scene_manager.update(dt)
            self.scene_manager.draw()
            
            self.window.update_display()
        self.window.quit()
        self.scene_manager.end()
        sys.exit()