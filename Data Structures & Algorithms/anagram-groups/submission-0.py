class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group=defaultdict(list)
        for x in strs:
            group[tuple(sorted(x))].append(x)
        lst=[]
        for key,val in group.items():
            lst.append(val)
        return lst