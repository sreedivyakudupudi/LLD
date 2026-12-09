from game_momento import GameMomento

class Game:
    def __init__(self, health, mana, level, pos):
        self.health = health
        self.mana = mana
        self.level = level
        self.position = pos

    def save(self):
        return GameMomento(self.health, self.mana, self.level, self.position.copy())

    def restore(self, momento):
       self.health = momento.health
       self.mana = momento.mana
       self.level = momento.level
       self.position = momento.position

    def __str__(self):
        return (
            f"Health: {self.health}, "
            f"Mana: {self.mana}, "
            f"Level: {self.level}, "
            f"Position: {self.position}"
        )