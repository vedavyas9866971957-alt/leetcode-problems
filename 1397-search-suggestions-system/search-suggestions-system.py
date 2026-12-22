class Solution:
    def suggestedProducts(self, products: list[str], searchWord: str) -> list[list[str]]:
        class Node:
            def __init__(self):
                self.children = {}
                self.end = False

        root = Node()
        products.sort()
        
        for word in products:
            curr = root
            for c in word:
                if c not in curr.children:
                    curr.children[c] = Node()
                curr = curr.children[c]
            curr.end = True

        def dfs(node, path, words):
            if len(words) == 3:
                return
            if node.end:
                words.append("".join(path))
            for c, nxt in node.children.items():
                dfs(nxt, path + [c], words)

        ans = []
        curr = root
        prefix = []
        
        for c in searchWord:
            prefix.append(c)
            if curr and c in curr.children:
                curr = curr.children[c]
                words = []
                dfs(curr, prefix, words)
                ans.append(words)
            else:
                curr = None
                ans.append([])
                
        return ans
