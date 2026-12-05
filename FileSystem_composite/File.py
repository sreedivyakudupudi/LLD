from FSItem import FSItem
class File(FSItem):
    def __init__(self, name, size):
        self.name = name
        self.size = size

    def get_size(self):
        return self.size

    def get_name(self):
        return self.name

    def display_structure(self, indent=0):
        print(' ' * indent + f'File: {self.name} (Size: {self.size} bytes)')

    def delete(self):
        print(f'Deleting file: {self.name}')