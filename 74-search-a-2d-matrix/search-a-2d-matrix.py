class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m=len(matrix)
        n=len(matrix[0])
       
        def binary():
            l=0
            r=m*n-1
            while(l<=r):
                mid=(l+r)//2
                ro=mid//n
                
                c=mid%n
                if matrix[ro][c]==target:
                    return True
                elif matrix[ro][c]<target:
                    l=mid+1
                else:
                    r=mid-1
               
            return False
        return binary()