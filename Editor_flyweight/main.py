from editor import Editor

def main():

    # Create an editor instance
    editor = Editor()

    # Add characters to the editor
    editor.add_char("A", 10, 20, "Arial", 12, "black")
    editor.add_char("B", 30, 40, "Arial", 12, "black", "Bold")
    editor.add_char("C", 50, 60, "Arial", 12, "black", "Italic")
    editor.add_char("D", 70, 80, "Times New Roman", 14, "blue")

    editor.get_char(10,20)

    # Render the editor content
    editor.render()

    editor.change_style(10, 20, "Arial", 12, "red", "Bold")

    editor.render()

    print("\nTotal styles: ", editor.style_factory.get_total_styles())

if __name__ == "__main__":
    main()