class Project:
    def __init__(self, title:str, target_progress:int, current_progress:int, reward:int, required_level:int, exp_reward:int):
        self.title = title
        self.target_progress = target_progress
        self.current_progress = current_progress
        self.reward = reward
        self.exp_reward = exp_reward
        self.required_level = required_level

    def add_progress(self, amount: float) -> bool:
        self.current_progress += amount
        if self.current_progress >= self.target_progress:
            return True
        return False

    def reset(self, new_title:str, new_target_progress:float, new_reward:int):
        self.title = new_title
        self.target_progress = new_target_progress
        self.reward = new_reward
        self.current_progress = 0

