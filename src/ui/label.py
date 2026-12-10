import pygame

class Label:
    def __init__(self,x:int,y:int,text:str, font_size:int=24, color:tuple= (255,255,255)):
        self.x = x
        self.y = y
        self.text = text
        self.font_size = font_size
        self.color = color
        self.font = pygame.font.Font(None, font_size)

    def set_text(self,new_text:str):
        self.text = new_text

    def draw(self, screen: pygame.Surface):
        surface = self.font.render(self.text, True, self.color)
        screen.blit(surface, (self.x, self.y))