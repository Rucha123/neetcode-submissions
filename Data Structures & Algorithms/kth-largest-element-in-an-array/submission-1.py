class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        h={}
        mh=[]
        
        for i in nums:
            heapq.heappush(mh,i)
            k-=1
            if k<0:
                heapq.heappop(mh)

        return mh[0]
        