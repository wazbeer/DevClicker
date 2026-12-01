import pygame


class Button:
    def __init__(self, x, y, width, height, text, on_click=None):
        self.rect = pygame.Rect(x,y,width,height)

        self.x = x
        self.y = y
        self.width = width
        self.height = height

        self.text = text

        self.on_click = on_click
        self.font = pygame.font.SysFont(None, 20)

        self.base_color = (60,60,70)
        self.hover_color = (90,90,110)
        self.text_color = (255,255,255)

        self.is_hovered = False

    def update(self):
        mouse_pos = pygame.mouse.get_pos()
        self.is_hovered = self.rect.collidepoint(mouse_pos)

    def handle_event(self,event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.is_hovered:
            if self.on_click:
                self.on_click()
            return True
        else:
            return False



    def draw(self,screen):

        color = self.hover_color if self.is_hovered else self.base_color
        pygame.draw.rect(screen, color, self.rect, border_radius=6)
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

