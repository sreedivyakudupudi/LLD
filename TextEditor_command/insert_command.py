from command import Command

class InsertCommand(Command):
    def __init__(self, editor, text, position=None):
        self.editor = editor
        self.text = text
        self.position = len(editor.get_content()) if position is None else position

    def execute(self):
        self.editor.insert_text(self.text, self.position)

    def undo(self):
        self.editor.delete_text(self.position, len(self.text))
