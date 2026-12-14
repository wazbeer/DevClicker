import pygame

from core.scene_manager import SceneManager
from models.player import Player
from scenes.game_scene import GameScene
from scenes.start_scene import StartScene
from storage.save_manager import SaveManager


class GameEngine:
    def __init__(self):
        pygame.init()
        pygame.mixer.pre_init(frequency=44100, size=-16, channels=2, buffer=512)
        self.save_manager = SaveManager()
        self.player = Player()
        saved_data = self.save_manager.load()
        if saved_data is not None:
            self.player.from_dict(saved_data)
        self.screen = pygame.display.set_mode((450, 750))
        pygame.display.set_caption("DevClicker")
        self.clock = pygame.time.Clock()
        self.running = True
        self.scene_manager = SceneManager()
        self.game_scene = GameScene(player=self.player, scene_manager=self.scene_manager)
        self.scene_manager.set_scene(StartScene(scene_manager=self.scene_manager, game_scene=self.game_scene))

    def run(self):
        while self.running:
            dt = self.clock.tick(60) / 1000
            self.handle_events()
            self.update(dt)
            self.render()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                save_data = self.player.to_dict()
                self.save_manager.save(save_data)
                self.running = False
                return
            self.scene_manager.handle_event(event)

    def update(self, dt:float):
        self.scene_manager.update(dt)

    def render(self):
        self.screen.fill((30, 30, 30))
        self.scene_manager.draw(self.screen)
        pygame.display.flip()
