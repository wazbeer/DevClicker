from scenes.base_scene import BaseScene


class SceneManager:
    def __init__(self, ):
        self.current_scene = None

    def set_scene(self, scene: BaseScene):
        self.current_scene = scene

    def handle_event(self, event):
        self.current_scene.handle_event(event)

    def update(self, dt):
        self.current_scene.update(dt)

    def draw(self, screen):
        self.current_scene.draw(screen)