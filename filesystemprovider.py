class FileNode:
    def __init__(self):
        self.children = {}
        self.is_file = False
        self.content = ""
class FileSystem:
    def __init__(self):
        self.root = FileNode()

    def _traverse(self, path):
        node = self.root
        if path == "/":
            return node

        parts = path.split("/")[1:]
        for part in parts:
            if part not in node.children:
                node.children[part] = FileNode()
            node = node.children[part]
        return node

    def mkdir(self, path):
        self._traverse(path)

    def add_file(self, path, content):
        node = self._traverse(path)
        node.is_file = True
        node.content = content

    def read_file(self, path):
        node = self._traverse(path)
        if node.is_file:
            return node.content
        return ""

    def ls(self, path):
        node = self._traverse(path)
        if node.is_file:
            return [path.split("/")[-1]]
        return sorted(node.children.keys())
if __name__ == "__main__":
    fs = FileSystem()

    fs.mkdir("/a/b/c")
    fs.add_file("/a/b/c/file.txt", "Hello Siva!")

    print(fs.ls("/"))          
    print(fs.ls("/a/b/c"))     
    print(fs.read_file("/a/b/c/file.txt"))