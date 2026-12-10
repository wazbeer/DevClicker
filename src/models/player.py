from models.project import Project
from models.upgrade import Upgrade

class Player:
    def __init__(self, money=0, click_power=1, passive_power=0.25):
        self.money = money
        self.click_power = click_power
        self.passive_power = passive_power
        #улучшения
        self.upgrades = [
            Upgrade("Клавиатура", base_cost=10, effect_type="click", effect_value=1.0),
            Upgrade("Кофеварка", base_cost=25, effect_type="passive", effect_value=1.5),
        ]
        #проекты
        self.projects = [
            Project("Скрипт на Python", target_progress=10, reward=5, required_level=2, exp_reward=10,current_progress=0),
            Project("Телеграм-бот", target_progress=40, reward=25, required_level=4, exp_reward=25,current_progress=0),
            Project("Интернет-магазин", target_progress=120, reward=90, required_level=8, exp_reward=60,current_progress=0),
            Project("Мобильная игра", target_progress=400, reward=350, required_level=12, exp_reward=200,current_progress=0),
        ]

        self.level = 1
        self.exp = 0
        self.exp_to_next_level = 20

    def add_money(self, money):
        self.money += money

    def spend_money(self, amount:int):
        if self.money >= amount:
            self.money -= amount
            return True
        else:
            return False

    def add_exp(self, exp:int):
        self.exp += exp
        while self.exp >= self.exp_to_next_level:
            self.exp -= self.exp_to_next_level
            self.level += 1
            self.exp_to_next_level = int(self.exp_to_next_level * 1.5)


    def to_dict(self) -> dict:
        return {
                "money": self.money,
                "level": self.level,
                "exp": self.exp,
                "exp_to_next_level": self.exp_to_next_level,
                "click_power": self.click_power,
                "passive_power": self.passive_power,
                "upgrades": [upgrade.to_dict() for upgrade in self.upgrades],
                "current_project": None
                }

    def from_dict(self, data: dict):
        self.money = data["money"]
        self.level = data["level"]
        self.exp = data["exp"]
        self.exp_to_next_level = data["exp_to_next_level"]
        self.click_power = data["click_power"]
        self.passive_power = data["passive_power"]
        saved_upgrades = data["upgrades"]
        for saved in saved_upgrades:
            for upgrade in self.upgrades:
                if upgrade.name == saved["name"]:
                    upgrade.level = saved["level"]
                    break