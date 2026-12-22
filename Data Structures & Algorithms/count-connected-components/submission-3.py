class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        p=[]

        for i in range(n):
            p.append(i)

        def find(u):
            if p[u]!=u:
                p[u]=find(p[u])
            return p[u]

        def union(u,v):

            r1=find(u)
            r2=find(v)
            if r1==r2:
                return False
            p[r2]=r1
            return True


        for u,v in edges:
            if union(u,v):
                n-=1

        return n

        
        