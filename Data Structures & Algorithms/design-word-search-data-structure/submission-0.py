class WordDictionary:

    def __init__(self):
        self.group={}

    def addWord(self, word: str) -> None:
        curr=self.group
        for x in word:
            if x not in curr:
                curr[x]={}
            curr=curr[x]
        curr['#']=True

    def search(self, word: str) -> bool:
        n=len(word)

        def dfs(i,curr):
            if i>=n:
                return '#' in curr
            if word[i]!='.' and word[i] not in curr:
                return False
            
            if word[i] in curr:
                if dfs(i+1,curr[word[i]]):
                    return True
            else:
                for x in curr.keys():
                    if x != '#' and dfs(i+1,curr[x]):
                        return True
            
            return False
            
        return dfs(0,self.group)