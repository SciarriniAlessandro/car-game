import pygame

class Renderer:
    
    def __init__(self, _screen):
        self.font = pygame.font.SysFont
        self.blit = _screen.blit
        self.rect = pygame.draw.rect
        self.polygon = pygame.draw.polygon
        self.line = pygame.draw.line
        self.circle = pygame.draw.circle
        self.fill = _screen.fill

        self.size = _screen.get_size

class Window:
    def __init__(self, title):
        pygame.init()
        self.width = 800
        self.height = 600
        self._screen = pygame.display.set_mode((self.width, self.height), pygame.RESIZABLE)
        pygame.display.set_caption(title)
        self.FPS = 60
        self.clock = pygame.time.Clock()
        self.renderer = Renderer(self._screen)
    
    @property
    def surface(self):
        return self._screen

    def update_frame(self):
        return self.clock.tick(self.FPS)
    
    def update_display(self):
        pygame.display.flip()
    
    def quit(self):
        pygame.quit()