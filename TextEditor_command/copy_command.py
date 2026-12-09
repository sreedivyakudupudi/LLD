from command import Command

class CopyCommand(Command):
    def __init__(self, editor, pos, len):
        self.editor = editor
        self.position = pos
        self.length = len

    def execute(self):
        self.editor.copy_text(self.position, self.length)

    def undo(self):
        print("copy command will not participate in undo redo operation")