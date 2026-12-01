from abc import ABC, abstractmethod

import pygame


class BaseScene(ABC):
    def __init__(self, scene_manager=None):
        self.scene_manager = scene_manager

    @abstractmethod
    def handle_event(self, event: pygame.event.Event):
        pass
    @abstractmethod
    def update(self, dt: float):
        pass
    @abstractmethod
    def draw(self, screen: pygame.Surface):
        pass