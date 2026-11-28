class Solution:
    def minWindow(self, s: str, t: str) -> str:
        freq1 = {}
        for i in t :
            freq1[i] = freq1.get(i,0)+1 
        start = 0 
        min_length  = float('inf')  
        left = 0 
        freq = {}
        have =0 
        need = len(freq1)
        for right,ch in enumerate(s):
            freq[ch] = freq.get(ch,0)+1 
            if ch in freq1 and freq[ch] == freq1[ch]:
                have +=1 
            while have == need :
                if (right-left+1)<min_length:
                    min_length = right - left +1 
                    start = left
                c = s[left]
                freq[c] -=1 
                if c in freq1 and freq[c] < freq1[c]:
                    have -=1 
                left +=1 
        return s[start:start+min_length] if min_length != float('inf') else "" 