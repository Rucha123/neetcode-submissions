class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        n1=len(nums1)
        n2=len(nums2)
        n=n1+n2
       

        if n1>n2:
            self.findMedianSortedArrays(nums2,nums1)
        
        l=0
        r=n1
        lp=(n1+n2)//2

        while l<=r:
            p1=(l+r)//2
            p2=lp-p1

            l1= -2**64 if p1==0 else nums1[p1-1]
            r1= 2**64 if p1==n1 else nums1[p1]
            l2= -2**64 if p2==0 else nums2[p2-1]
            r2= 2**64 if p2==n2 else nums2[p2]

            if l1>r2:
                r=p1-1
            elif l2>r1:
                l=p1+1

            else:
                if n%2==0:
                    return (max(l1,l2)+min(r1,r2))/2
                else:
                    return min(r1,r2)



        