from src.gameplay.scenes import Game


class SceneManager:

    def __init__(self, renderer):
        self.renderer = renderer
        self.scenes = [Game]
        self.active_index = 0
        self.active_scene = self.scenes[self.active_index](self.renderer)
    
    def event_handler(self, e: dict):
        self.active_scene.event_handler(e)
    
    def update(self, dt):
        self.active_scene.update(dt)
    
    def draw(self):
        self.active_scene.draw()
    
    def end(self):
        self.active_scene.end()