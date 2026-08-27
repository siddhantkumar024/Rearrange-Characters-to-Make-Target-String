class Solution:
    def rearrangeCharacters(self, s: str, target: str) -> int:
        d={}
        d1={}
        f=list(target)
        for nu in s:
            if nu not in d and nu in f:
                d[nu]=1
            elif nu in d and nu in f:
                d[nu]+=1
        for nu in target:
            if nu not in d1:
                d1[nu]=1
            elif nu in d1:
                d1[nu]+=1
        minf=float('inf')
        print(d,d1)
        for wit in d1:
            if wit not in d:
                return 0
            s=(d[wit]//d1[wit])
            minf=min(minf,s)        
        return minf


        
