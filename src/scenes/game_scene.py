import pygame

from scenes.base_scene import BaseScene
from ui.progress_bar import ProgressBar
from ui.button import Button
from models.project import Project

class GameScene(BaseScene):
    def __init__(self, scene_manager=None):
        super().__init__(scene_manager)
        self.current_project = Project(title="Hello World Script", target_progress=10,current_progress=0, reward=5)
        self.money = 0
        self.click_power = 1
        self.progress_bar = ProgressBar(x=25, y=30, width=400, height=40, max_value=self.current_project.target_progress)
        self.upgrade_button = Button(
            x=380, y=100, width=60, height=200,
            text="UPG",
            on_click=self.open_upgrades
        )


    def open_upgrades(self):
        print("open upgrades")
    def handle_event(self, event: pygame.event.Event) -> None:
        if self.upgrade_button.handle_event(event):
            return

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:


            # 1. Добавляем прогресс в модель проекта
            is_completed = self.current_project.add_progress(self.click_power)

            # 2. Если проект завершен - награждаем игрока и берем новый заказ
            if is_completed:
                self.money += self.current_project.reward
                print(f"Проект сдан! Заработано: {self.current_project.reward}$. Всего денег: {self.money}$")
                self.current_project.reset(
                    new_title="Landing Page",
                    new_target_progress=self.current_project.target_progress * 2,
                    new_reward=self.current_project.reward * 2
                )

            # 3. Передаем актуальные числа в прогресс-бар:
            self.progress_bar.max_value = int(self.current_project.target_progress)
            self.progress_bar.set_value(int(self.current_project.current_progress))


    def update(self,dt):
        self.upgrade_button.update()

    def draw(self,screen):
        self.progress_bar.draw(screen)
        self.upgrade_button.draw(screen)
