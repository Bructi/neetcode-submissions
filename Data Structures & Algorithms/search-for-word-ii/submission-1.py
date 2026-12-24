class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        rows, cols = len(board), len(board[0])
        result = set()
        trie = {}

        for word in words:
            node = trie
            for char in word:
                if char not in node:
                    node[char] = {}
                node = node[char]
            node["word"] = word

        def backtrack(r, c, parent, path):
            letter = board[r][c]
            curr_node = parent[letter]

            if "word" in curr_node:
                result.add(curr_node["word"])
                del curr_node["word"]

            board[r][c] = "#"

            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] in curr_node:
                    backtrack(nr, nc, curr_node, path + board[nr][nc])

            board[r][c] = letter
            if not curr_node:
                del parent[letter]

        for r in range(rows):
            for c in range(cols):
                if board[r][c] in trie:
                    backtrack(r, c, trie, board[r][c])

        return list(result)
