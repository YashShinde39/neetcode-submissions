class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        i,j=0,len(matrix)-1
        while i<=j:
            m=(i+j)//2
            if matrix[m][0]<=target and matrix[m][-1]>=target:
                l,r=0,len(matrix[0])-1
                while l<=r:
                    n=(l+r)//2
                    if matrix[m][n]==target:
                        return True
                    elif matrix[m][n]>target:
                        r=n-1
                    else:
                        l=n+1
                return False
            elif matrix[m][0]>target:
                j=m-1
            else:
                i=m+1
        return False