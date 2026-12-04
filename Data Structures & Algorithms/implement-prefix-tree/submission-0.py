# class TrieNode:
#     def __init__(self):
#         self.children={}
#         self.endOfWord=False

class PrefixTree:

    def __init__(self):
        self.group={}

    def insert(self, word: str) -> None:
        node=self.group
        for c in word:
            if c not in node:
                node[c]={}
            node=node[c]
        node['#']=True

    def search(self, word: str) -> bool:
        node=self.group
        for c in word:
            if c not in node:
                return False
            node=node[c]
        return True if '#' in node else False

    def startsWith(self, prefix: str) -> bool:
        node=self.group
        for c in prefix:
            if c not in node:
                return False
            node=node[c]
        return True