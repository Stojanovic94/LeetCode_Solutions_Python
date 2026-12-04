class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        
        l=0
        for i in range(len(s)-1,-1,-1):
            if s[l]==s[i]:
                return l
            l+=1
        return -1
        
        '''l=0
        r=len(s)-1
        while l<=r:
            if s[l]==s[r]:
                return l
            l+=1
            r-=1
        return -1'''