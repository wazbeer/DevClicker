import pygame


class ProgressBar():
    def __init__(self, x:int, y:int, width:int, height:int, max_value:int):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.max_value = max_value
        self.rect = pygame.Rect(x, y, width, height)
        self.bg_color = (50, 50, 50)
        self.fill_color = (0, 180, 216)
        self.text_color = (255, 255, 255)
        self.current_value = 0
        self.font = pygame.font.Font(None, 24)

    def set_value(self, value:int):
        self.current_value = max(0, min(value, self.max_value))


    def draw(self, screen):
        ratio = min(max(self.current_value / self.max_value, 0.0), 1.0)
        fill_width = int(self.rect.width * ratio)
        pygame.draw.rect(screen, self.bg_color, self.rect, border_radius=8)
        fill_rect = pygame.Rect(self.rect.x, self.rect.y, fill_width, self.rect.height)
        pygame.draw.rect(screen, self.fill_color, fill_rect, border_radius=8)
        text_surface = self.font.render(f"{self.current_value} / {self.max_value}", True, (255, 255, 255))
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)