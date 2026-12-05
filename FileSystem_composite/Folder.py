from FSItem import FSItem
class Folder(FSItem):
    def __init__(self, name):
        self.name = name
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def get_size(self):
        total_size = 0
        for item in self.items:
            total_size += item.get_size()
        return total_size

    def get_name(self):
        return self.name

    def display_structure(self, indent=0):
        print(' ' * indent + f'Folder: {self.name}')
        for item in self.items:
            item.display_structure(indent + 2)

    def delete(self):
        for item in self.items:
            item.delete()

        print(f'Deleting folder: {self.name}')
        self.items.clear()