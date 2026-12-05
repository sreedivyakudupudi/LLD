from style_factory import StyleFactory
from char import Char

class Editor:
    def __init__(self):
        self.chars = {}
        self.style_factory = StyleFactory()

    def add_char(self, char, x_pos, y_pos, font, size, color, format=None):
        if (x_pos, y_pos) in self.chars:
            print(f"Character already exists at position ({x_pos}, {y_pos}).")
            return
        style = self.style_factory.get_style(font, size, color, format)
        new_char = Char(char, x_pos, y_pos, style)
        self.chars[(x_pos, y_pos)] = new_char

    def render(self):
        for character in self.chars.values():
            print(f"\nChar: '{character.char}' at ({character.x_pos}, {character.y_pos}) with Style: Font={character.style.font}, Size={character.style.size}, Color={character.style.color}, Format={character.style.format}")

    def get_char(self, x_pos, y_pos):
        character = self.chars.get((x_pos, y_pos))
        if(character):
            print(f"\nChar:  at ({character.x_pos}, {character.y_pos}) is ", character.char, " with Style: Font={character.style.font}, Size={character.style.size}, Color={character.style.color}, Format={character.style.format}")
        else:
            print("\ncharacter is not present at given position")

    def change_style(self, x_pos, y_pos, font, size, color, format=None):
        character = self.chars.get((x_pos, y_pos))
        if(character):
            print(f"changing character {character.char} style from Font={character.style.font}, Size={character.style.size}, Color={character.style.color}, Format={character.style.format} to Font={font}, Size={size}, Color={color}, Format={format}")
            new_style = self.style_factory.get_style(font, size, color, format)
            character.style = new_style

        else:
            print("\ncharacter is not present at given position")
        