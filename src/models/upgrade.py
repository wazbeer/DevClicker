class Upgrade:
    def __init__(self, name:str, base_cost:int, effect_type:str, effect_value:float, cost_multiplier:float=1.5):
        self.name = name
        self.base_cost = base_cost
        self.cost_multiplier = cost_multiplier
        self.effect_type = effect_type
        self.effect_value = effect_value
        self.level = 0

    def get_cost(self):
        return int(self.base_cost * (self.cost_multiplier ** self.level))

    def buy(self, player):
        cost = self.get_cost()
        if player.spend_money(cost):
            self.level += 1
            if self.effect_type == "click":
                player.click_power += self.effect_value
            elif self.effect_type == "passive":
                player.passive_power += self.effect_value

            return True
        else:
            return False

    def to_dict(self):
        return {
            "name": self.name,
            "level": self.level
        }
