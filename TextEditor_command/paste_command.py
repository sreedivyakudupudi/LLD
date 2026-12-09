from command import Command

class PasteCommand(Command):
    def __init__(self, editor, position):
        self.editor = editor
        self.position = position
        self.text = None

    def execute(self):
        if self.text is None:
            self.text = self.editor.get_content()
        self.editor.insert_text(self.text, self.position)

    def undo(self):
        self.editor.delete_text(self.position, len(self.text))