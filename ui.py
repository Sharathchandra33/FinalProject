import pygame

# Button class for UI
class Button:
    def __init__(self, text, x, y, width, height, callback, color=(173, 216, 230)):
        self.text = text
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.callback = callback

    def draw(self, surface, font, text_color=(0, 0, 0)):
        pygame.draw.rect(surface, self.color, self.rect, border_radius=10)
        text_surface = font.render(self.text, True, text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)
