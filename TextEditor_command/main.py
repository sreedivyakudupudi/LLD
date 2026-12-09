from text_editor import TextEditor
from insert_command import InsertCommand
from delete_command import DeleteCommand
from copy_command import CopyCommand
from paste_command import PasteCommand
from invoker import Invoker

def main():
    invoker = Invoker()
    editor = TextEditor()

    invoker.execute(InsertCommand(editor, "Hello World!"))
    print(editor.get_content())

    invoker.execute(DeleteCommand(editor, 3, 2))
    print(editor.get_content())

    invoker.execute(CopyCommand(editor, 1, 5))

    invoker.execute(PasteCommand(editor, len(editor.get_content())))
    print(editor.get_content())

    invoker.execute(DeleteCommand(editor, 3, 2))
    print(editor.get_content())

    print("\nUndo recent change")
    invoker.undo()
    print(editor.get_content())

    print("\nRedo last change")
    invoker.redo()
    print(editor.get_content())

    print("\ninsert at 4th position")
    invoker.execute(InsertCommand(editor, " ==== ", 4))
    print(editor.get_content())

    print("\ninsert at end position")
    invoker.execute(InsertCommand(editor, " Bye"))
    print(editor.get_content())

    print("\nUndo recent change")
    invoker.undo()
    print(editor.get_content())

    print("\nRedo last change")
    invoker.redo()
    print(editor.get_content())


if __name__ == "__main__":
    main()