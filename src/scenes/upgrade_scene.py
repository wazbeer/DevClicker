import pygame

from scenes.base_scene import BaseScene
from ui.button import Button
from ui.label import Label


class UpgradeScene(BaseScene):
    def __init__(self, scene_manager, player, game_scene):
        super().__init__(scene_manager)
        self.player = player
        self.game_scene = game_scene

        self.title_label = Label(x=150, y=20, text="Upgrade", font_size=36)

        self.back_button = Button(x=15, y=15, width=60, height=35, text="<--", on_click=self.go_back)

        self.upgrades = self.player.upgrades
        self.money_label = Label(x=300, y=20, text=f"Баланс: {self.player.money}$", color=(255, 215, 0))

        self.upgrade_buttons = []
        start_y = 320
        btn_height = 50
        spacing = 15
        for i, upgrade in enumerate(self.upgrades):
            y = start_y + i * (btn_height + spacing)
            text = self.get_upgrade_text(upgrade)
            btn = Button(x=25, y=y, width=400, height=btn_height, text=text, on_click=lambda idx=i: self.buy_upgrade(idx))
            self.upgrade_buttons.append(btn)

    def get_upgrade_text(self, upgrade):
        text = ""
        if upgrade.effect_type == "passive":
            text = f"+{upgrade.effect_value} в сек"
        elif upgrade.effect_type == "click":
            text = f"+{upgrade.effect_value} к клику"
        return f"{upgrade.name} (ур. {upgrade.level}) [{text}] - {upgrade.get_cost()}"

    def buy_upgrade(self,index):
        upgrade = self.upgrades[index]
        if upgrade.buy(self.player):
            self.upgrade_buttons[index].text = self.get_upgrade_text(upgrade)
            self.money_label.set_text(f"Баланс: {self.player.money}$")

    def go_back(self):
        self.scene_manager.set_scene(self.game_scene)

    def handle_event(self, event: pygame.event.Event):
        self.back_button.handle_event(event)
        for btn in self.upgrade_buttons:
            btn.handle_event(event)

    def update(self, dt):
        self.back_button.update()
        for btn in self.upgrade_buttons:
            btn.update()

    def draw(self, screen):
        self.title_label.draw(screen)
        self.back_button.draw(screen)
        self.money_label.draw(screen)

        for btn in self.upgrade_buttons:
            btn.draw(screen)


        pygame.draw.rect(screen, (80, 80, 90), pygame.Rect(75, 80, 300, 160), border_radius=12)
        pygame.draw.rect(screen, (20, 20, 25), pygame.Rect(85, 90, 280, 140), border_radius=8)
        pygame.draw.rect(screen, (60, 60, 70), pygame.Rect(210, 240, 30, 40))
        pygame.draw.rect(screen, (80, 80, 90), pygame.Rect(165, 280, 120, 15), border_radius=4)