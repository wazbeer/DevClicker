import pygame

from scenes.base_scene import BaseScene
from scenes.project_scene import ProjectScene
from scenes.upgrade_scene import UpgradeScene
from ui.label import Label
from ui.progress_bar import ProgressBar
from ui.button import Button
from models.project import Project

class GameScene(BaseScene):
    def __init__(self, scene_manager=None, player=None):
        super().__init__(scene_manager)
        self.player = player
        self.current_project = Project(title="Hello World Script", target_progress=10,current_progress=0, reward=5, required_level=0, exp_reward = 3)
        self.progress_bar = ProgressBar(x=25, y=30, width=400, height=40, max_value=self.current_project.target_progress)
        self.upgrade_button = Button(
            x=380, y=100, width=60, height=150,
            text="U\nP\nG\nR\nA\nD\nE\nS",
            on_click=self.open_upgrades
        )

        self.project_button = Button(
            x=380, y=260, width=60, height=150,
            text="P\nR\nO\nJ\nE\nC\nT\nS",
            on_click=self.open_projects
        )

        self.collide_zone = pygame.Rect(60, 470, 500, 250)

        #отображение текста на экране
        self.money_label = Label(x=25, y=5, text="Баланс: 0$", color=(255, 215, 0))
        self.project_label = Label(x=120, y=75, text='Проект: "Hello_world Script"', color=(255, 255, 255))
        self.stat_label = Label(x=10, y=675, text="Сила Клика: 1\nПассивная Сила: 0\nУровень: 1\nДо следующего уровня:0")
        self.left_exp = 0


    def open_upgrades(self):
        upgrade_button = UpgradeScene(self.scene_manager, self.player, self)
        self.scene_manager.set_scene(upgrade_button)

    def open_projects(self):
        project_button = ProjectScene(self.scene_manager, self.player, self)
        self.scene_manager.set_scene(project_button)

    def complete_project(self):
        self.player.add_money(self.current_project.reward)
        self.player.add_exp(self.current_project.exp_reward)
        self.current_project.current_progress = 0

    def handle_event(self, event: pygame.event.Event) -> None:
        if self.upgrade_button.handle_event(event):
            return
        if self.project_button.handle_event(event):
            return
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.collide_zone.collidepoint(event.pos):
            is_completed = self.current_project.add_progress(self.player.click_power)

            if is_completed:
                self.complete_project()

        if event.type == pygame.KEYDOWN and event.key == pygame.K_m:
            self.player.add_money(1000)

    def update(self,dt):
        self.upgrade_button.update()
        self.project_button.update()

        passive_progress = self.player.passive_power * dt
        is_completed = self.current_project.add_progress(passive_progress)

        if is_completed:
            self.complete_project()
        self.progress_bar.max_value = int(self.current_project.target_progress)
        self.progress_bar.set_value(int(self.current_project.current_progress))
        self.money_label.set_text(f"Баланс: {self.player.money}$")
        self.project_label.set_text(f"Проект: {self.current_project.title}")
        self.left_exp = round(self.player.exp_to_next_level - self.player.exp)
        self.stat_label.set_text(f"Сила Клика: {self.player.click_power}\nПассивная Сила: {self.player.passive_power}\n"
                                 f"Уровень: {self.player.level}\nДо следующего уровня {self.left_exp}")

    def draw(self,screen):
        # отрисовка стола //placeholder
        pygame.draw.rect(screen, (56, 52, 52), pygame.Rect(50, 470, 500, 2500), border_radius=6)  # зона коллизии
        # монитор
        pygame.draw.rect(screen, (60, 60, 70), pygame.Rect(120, 600, 20, 50), border_radius=5)  # ножка
        pygame.draw.rect(screen, (80, 80, 90), pygame.Rect(60, 510, 150, 105), border_radius=5)  # монитор
        pygame.draw.rect(screen, (80, 80, 90), pygame.Rect(80, 640, 100, 10), border_radius=5)

        # стол
        pygame.draw.rect(screen, (100, 100, 100), pygame.Rect(75, 660, 500, 100), border_radius=5)  # серая часть стола
        pygame.draw.rect(screen, (0, 0, 0), pygame.Rect(65, 650, 500, 10), border_radius=5)  # столешница

        self.progress_bar.draw(screen)
        self.upgrade_button.draw(screen)
        self.project_button.draw(screen)
        self.money_label.draw(screen)
        self.project_label.draw(screen)
        self.stat_label.draw(screen)