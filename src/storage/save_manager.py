import json
import os

class SaveManager:
    def __init__(self,filename="saves/save.json"):
        self.filename = filename
        os.makedirs("saves", exist_ok=True)

    def save(self, data:dict):
        with open(self.filename,"w", encoding="utf-8") as f:
            json.dump(data,f, indent=4, ensure_ascii=False)

    def load(self)->dict:
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data
        except FileNotFoundError:
            return None