class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        lst=set()
        nums.sort()
        for i in range(len(nums)):
            j=i+1
            k=len(nums)-1
            while j<k:
                arr=(nums[i],nums[j],nums[k])
                total=sum(list(arr))
                if total==0:
                    lst.add(arr)
                    j+=1
                    k-=1
                elif total>0:
                    k-=1
                else:
                    j+=1
        answer=[]
        for x in lst:
            answer.append(list(x))
        return answer