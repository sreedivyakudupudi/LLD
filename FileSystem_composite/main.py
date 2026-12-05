from Folder import Folder
from File import File

def main():
    folder1 = Folder("Folder1")
    file1 = File("File1.txt", 100)
    file2 = File("File2.txt", 200)
    folder1.add_item(file1)
    folder1.add_item(file2)

    folder2 = Folder("Folder2")
    file3 = File("File3.txt", 300)
    folder2.add_item(file3)
    folder1.add_item(folder2)

    print("File System Structure:")
    folder1.display_structure()
    folder2.display_structure()

    print("\nTotal Size of Folder1:", folder1.get_size(), "bytes")
    print("Total Size of Folder2:", folder2.get_size(), "bytes")

    print("\nDeleting Folder1:")
    folder1.delete()

    print("\nFile System Structure after deletion:",
          folder1.display_structure())

if __name__ == "__main__":
    main()