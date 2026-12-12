class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1=float('-inf')
        max2=float('-inf')
        for i in nums:
            temp=abs(i)
            if temp>max1:
                max2=max1
                max1=temp
            elif temp>max2:
                max2=temp
        return max(max1*max2*10**5, max2*max1*(-10**5))