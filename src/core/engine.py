import pygame

from scenes.game_scene import GameScene


class GameEngine:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((450, 750))
        pygame.display.set_caption("DevClicker")
        self.clock = pygame.time.Clock()
        self.running = True
        self.current_scene = GameScene()

    def run(self):
        while self.running:
            dt = self.clock.tick(60) / 1000
            self.handle_events()
            self.update(dt)
            self.render()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                return
            self.current_scene.handle_event(event)

    def update(self, dt:float):
        self.current_scene.update(dt)
        pass

    def render(self):
        self.screen.fill((30, 30, 30))
        self.current_scene.draw(self.screen)
        pygame.display.flip()
