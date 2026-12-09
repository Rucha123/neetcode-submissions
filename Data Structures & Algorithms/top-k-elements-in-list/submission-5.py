class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        h={}
        mh=[]
        c=0
        res=[]

        for i in nums:
            if i not in h:
                h[i]=1
            else:
                h[i]+=1

                

        for i in h:
            heapq.heappush(mh,[-h[i],i])

        while k>0:
            c,wrd=heapq.heappop(mh)
            res.append(wrd)
            k-=1
    
        return res
  
         




        