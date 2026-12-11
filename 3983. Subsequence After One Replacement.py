class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        i = j = 0
        n = len(s)
        if n > len(t):
            return False
        for ch in t:
            if i == j or ch == s[j]:
                j += 1
                if j == n:
                    return True
            if ch == s[i]:
                i += 1
        return False