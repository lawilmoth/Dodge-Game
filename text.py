

class Text:
    def __init__(self, text, font, color, pos) -> None:
        self.font = font
        self.color = color
        self.pos = pos
        self.set_text(text)

    def set_text(self, text):
        self.image = self.font.render(text, True, self.color)
        self.rect = self.image.get_rect(topleft=self.pos)

    def draw(self, surface):
        surface.blit(self.image, self.rect)