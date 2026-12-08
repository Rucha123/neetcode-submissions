class Solution:
    def numBusesToDestination(self, routes: List[List[int]], source: int, target: int) -> int:

        vr=set()
        vb=set()
        vb.add(source)
        q=deque()
        q.append(source)
        c=0

        adj=defaultdict(list)

        if source == target:
            return 0

        for i in range(len(routes)):
            for j in routes[i]:
                adj[j].append(i)

        print(adj)
        while q:
            c+=1
            for i in range(len(q)):
                cur=q.popleft()

                for k in adj[cur]:
                    if k in vr:
                        continue
                    vr.add(k)
                    for j in routes[k]:
                        if j == target:
                            return c
                        if j not in vb:
                            vb.add(j)
                            q.append(j)

        return -1

    




        