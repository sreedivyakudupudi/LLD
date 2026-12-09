class GameHistory:
    def __init__(self):
        self.history = []

    def add_momento(self, momento):
        self.history.append(momento)

    def undo(self):
        if self.history:
            return self.history.pop()
        else:
            print("Nothing to Undo!!")
            return None

    

    