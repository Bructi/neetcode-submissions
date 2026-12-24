class WordDictionary:
    def __init__(self):
        self.children = {}
        self.is_word = False

    def addWord(self, word: str) -> None:
        node = self
        for char in word:
            if char not in node.children:
                node.children[char] = WordDictionary()
            node = node.children[char]
        node.is_word = True

    def search(self, word: str) -> bool:
        def search_from(node, index):
            if index == len(word):
                return node.is_word
            char = word[index]
            if char == ".":
                return any(search_from(child, index + 1) for child in node.children.values())
            if char not in node.children:
                return False
            return search_from(node.children[char], index + 1)

        return search_from(self, 0)
