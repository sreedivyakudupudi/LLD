class TextEditor:
    def __init__(self):
        self.content = ""
        self.clipboard = ""

    def insert_text(self, text, position):
        self.content = self.content[:position] + text + self.content[position:]
        print(f"Inserted text: '{text}'")

    def delete_text(self, position, length):
        self.content = self.content[:position] + self.content[position + length:]
        print(f"Deleted text from position {position} with length {length}")

    def get_content(self):
        return self.content

    def copy_text(self, position, length):
        self.clipboard = self.content[position:position + length]
        print(f"Copied text: '{self.clipboard}'")
