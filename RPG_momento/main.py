from game import Game
from game_history import GameHistory


def main():
    # Create the game
    game = Game(health=100, mana=50, level=1, pos=[10, 20])

    # Create history manager
    history = GameHistory()

    print("Initial Game State:")
    print(game)

    # Save the initial state
    history.add_momento(game.save())

    # Make some changes
    game.health = 70
    game.mana = 30
    game.level = 2
    game.position = [20, 30]

    print("\nAfter playing the game:")
    print(game)

    # Save the updated state
    history.add_momento(game.save())

    # Make further changes
    game.health = 40
    game.mana = 10
    game.level = 3
    game.position = [50, 60]

    print("\nAfter playing further:")
    print(game)

    # Undo to the previous saved state
    memento = history.undo()
    if memento:
        game.restore(memento)

    print("\nAfter first undo:")
    print(game)

    # Undo to the initial saved state
    memento = history.undo()
    if memento:
        game.restore(memento)

    print("\nAfter second undo:")
    print(game)


if __name__ == "__main__":
    main()