class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        i=0
        s=0
        m=nums[0]


        for j in range(len(nums)):
            if s<0:
                s=0
            s+=nums[j]
            m=max(m,s)

        return m