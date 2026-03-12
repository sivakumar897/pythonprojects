class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
class AutocompleteSystem:
    def __init__(self):
        self.root = TrieNode()

    # Insert word
    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True

    # Search prefix node
    def _search_prefix(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node

    # DFS to collect words
    def _dfs(self, node, prefix, results):
        if node.is_end:
            results.append(prefix)

        for char in node.children:
            self._dfs(node.children[char], prefix + char, results)

    # Autocomplete
    def autocomplete(self, prefix):
        node = self._search_prefix(prefix)
        results = []

        if not node:
            return results

        self._dfs(node, prefix, results)
        return results
if __name__ == "__main__":
    system = AutocompleteSystem()

    words = ["apple", "application", "april", "banana", "bat"]
    for word in words:
        system.insert(word)

    print(system.autocomplete("ap"))
    print(system.autocomplete("ba"))