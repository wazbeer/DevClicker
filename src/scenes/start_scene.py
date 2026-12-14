import pygame

from scenes.base_scene import BaseScene
from ui.button import Button
from ui.label import Label


class StartScene(BaseScene):
    def __init__(self, scene_manager, game_scene):
        super().__init__(scene_manager)
        self.start_button = Button(x=125,y=350, text="Начать Карьеру", width=200, height=50, on_click=self.start_game)
        self.quit_button = Button(x=125,y=425, text="Выйти", width=200, height=50, on_click=self.quit_game)
        self.game_name = Label(x=135, y=200,text="DevClicker",font_size=50,color=(255,255,255))
        self.game_scene = game_scene

    def start_game(self):
        self.scene_manager.set_scene(self.game_scene)

    def quit_game(self):
        pygame.event.post(pygame.event.Event(pygame.QUIT))

    def handle_event(self, event: pygame.event.Event):
        self.start_button.handle_event(event)
        self.quit_button.handle_event(event)

    def update(self, dt):
        self.start_button.update()
        self.quit_button.update()

    def draw(self,screen):
        self.start_button.draw(screen)
        self.quit_button.draw(screen)
        self.game_name.draw(screen)