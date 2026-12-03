class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        group=set()
        max_len=0
        prev=0
        for i in range(len(s)):
            if s[i] in group:
                max_len=max(max_len,len(group))
                j=prev
                while j<i:
                    group.remove(s[j])
                    if s[j]==s[i]:
                        break
                    j+=1
                prev=j+1
            group.add(s[i])
        max_len=max(max_len,len(group))
        return max_len