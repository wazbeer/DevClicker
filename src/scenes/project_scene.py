import pygame

from scenes.base_scene import BaseScene
from ui.button import Button
from ui.label import Label


class ProjectScene(BaseScene):
    def __init__(self, scene_manager, player, game_scene):
        super().__init__(scene_manager)
        self.player = player
        self.game_scene = game_scene

        self.title_label = Label(x=150, y=20, text="WorkYou.ru", font_size=36)

        self.back_button = Button(x=15, y=15, width=60, height=35, text="<--", on_click=self.go_back)

        self.projects = self.player.projects

        self.project_buttons = []
        start_y = 320
        btn_height = 50
        spacing = 15
        for i, project in enumerate(self.projects):
            y = start_y + i * (btn_height + spacing)
            text = self.get_project_text(project)
            btn = Button(x=25, y=y, width=400, height=btn_height, text=text, on_click=lambda idx=i: self.select_project(idx))
            self.project_buttons.append(btn)

    def get_project_text(self, project):
        return f"Название: {project.title}\n Награда: {project.reward}$. Нужный уровень: {project.required_level}"

    def select_project(self,index):
        chosen_project = self.projects[index]
        if self.player.level >= chosen_project.required_level:
            self.game_scene.current_project = chosen_project
            self.go_back()
        else:
            pass

    def go_back(self):
        self.scene_manager.set_scene(self.game_scene)

    def handle_event(self, event: pygame.event.Event):
        self.back_button.handle_event(event)
        for btn in self.project_buttons:
            btn.handle_event(event)

    def update(self, dt):
        self.back_button.update()
        for btn in self.project_buttons:
            btn.update()

    def draw(self, screen):
        self.title_label.draw(screen)
        self.back_button.draw(screen)

        for btn in self.project_buttons:
            btn.draw(screen)


        pygame.draw.rect(screen, (80, 80, 90), pygame.Rect(75, 80, 300, 160), border_radius=12)
        pygame.draw.rect(screen, (20, 20, 25), pygame.Rect(85, 90, 280, 140), border_radius=8)
        pygame.draw.rect(screen, (60, 60, 70), pygame.Rect(210, 240, 30, 40))
        pygame.draw.rect(screen, (80, 80, 90), pygame.Rect(165, 280, 120, 15), border_radius=4)