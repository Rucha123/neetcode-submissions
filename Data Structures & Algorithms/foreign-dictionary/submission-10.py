class Solution:
    def foreignDictionary(self, words: List[str]) -> str:

        q=deque()
        adj =defaultdict(list)
        d={}
        res=""

        for word in words:
            for w in word:
                adj[w]=[]
                d[w]=0
        for word in range(len(words)-1):
            w1=words[word]
            w2=words[word+1]
            ml=min(len(w1),len(w2))

            if len(w1)>len(w2):
                if w1[:ml]==w2[:ml]:
                    return ""

            for i in range(ml):
                if w1[i]!=w2[i]:
                    if w2[i] not in adj[w1[i]]:
                        adj[w1[i]].append(w2[i])
                        d[w2[i]]+=1
                    break

        for i in d:
            if d[i]==0:
                q.append(i)

        while q:
            cur=q.popleft()
            res+=cur

            for i in adj[cur]:
                d[i]-=1
                if d[i]==0:
                    q.append(i)

        return res if len(res)==len(d) else ""



        