class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        freq = {}
        for i in range(len(s1)):
            freq[s1[i]] = freq.get(s1[i],0)+1 
        left = 0 
        d = {}
        for i in range(len(s1)):
            d[s2[i]] = d.get(s2[i],0)+1 
        if d == freq :
            return True 
        for i in range(len(s1),len(s2)):
            d[s2[i]] = d.get(s2[i],0)+1
            d[s2[left]] -=1 
            if d[s2[left]]==0 :
                del d[s2[left]]
            left +=1 
            if d== freq :
                return True 
        return False