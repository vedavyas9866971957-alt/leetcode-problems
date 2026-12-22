class Solution:
    def suggestedProducts(self, products: list[str], searchWord: str) -> list[list[str]]:
        class Node:
            def __init__(self):
                self.children = {}
                self.suggestions = []

        root = Node()
        products.sort()

        for word in products:
            curr = root
            for c in word:
                if c not in curr.children:
                    curr.children[c] = Node()
                curr = curr.children[c]
                if len(curr.suggestions) < 3:
                    curr.suggestions.append(word)

        ans = []
        curr = root
        for c in searchWord:
            if curr and c in curr.children:
                curr = curr.children[c]
                ans.append(curr.suggestions)
            else:
                curr = None
                ans.append([])

        return ans
