from command import Command

class DeleteCommand(Command):
    def __init__(self, editor, position, length):
        self.editor = editor
        self.position = position
        self.length = length
        self.text = editor.get_content()[position:(position+length)]
        # print("len of content:", len(editor.get_content()))
        # print("text is:", editor.get_content())

    def execute(self):
        self.editor.delete_text(self.position, self.length)

    def undo(self):
        self.editor.insert_text(self.text, self.position)
