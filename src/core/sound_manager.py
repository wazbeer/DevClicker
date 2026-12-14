import pygame

#доделать однажды
class SoundManager:
    def __init__(self, sound_paths: dict[str, tuple[str, float]], sounds: dict[str, pygame.mixer.Sound], muted: bool):
        pygame.mixer.init()
        self.sounds = sounds
        self.sound_path = sound_paths
        self.muted = muted


    def _load_sounds(self):
        for sound in self.sounds:
            try:
                pygame.mixer.music.load(self.sound_path)
                sound 
            except FileNotFoundError:
                print("Звук не найден или не работает!")


    def play(self, name:str):
        if self.muted:
            return
        else:
            try:
                self.sounds[name].play()
            except KeyError:
                print("KeyError")