class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        h={0:1}
        c=0
        s=0

        for i in range(len(nums)):
            s+=nums[i]

            if s-k in h:
                c+=h[s-k]
                
            if s not in h:
                h[s]=1
            else:
                h[s]+=1

        return c