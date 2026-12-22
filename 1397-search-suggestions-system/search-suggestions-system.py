class Solution:
    def suggestedProducts(self, products: list[str], searchWord: str) -> list[list[str]]:
        class node:
            def __init__(self):
                self.children=dict()
                self.end=False

        class trie:
            def __init__(self):
                self.root=node()
            def  insert(self,word):
                curr=self.root
                for c in word:
                    if c not in curr.children:
                        curr.children[c]=node()
                    curr=curr.children[c]
                curr.end=True

            def searchw(self,prefix):
                
                curr=self.root
                words=[]
                for c in prefix:
                    if c not in curr.children:
                        return words
                    curr=curr.children[c]
                def _dfs(curr,path):
                    if len(words)==3:
                            return
                    if curr.end:
                        words.append("".join(path))
                        if len(words)==3:
                            return
                    for c,n in curr.children.items():
                        _dfs(n,path+[c])
                _dfs(curr,list(prefix))
                return words
        tri=trie()
        products.sort()
        for word in products:
            tri.insert(word)
        ans=[]

        for i in range(1,len(searchWord)+1):
            words=tri.searchw(searchWord[:i])

            ans.append(words[:3])
        return ans


