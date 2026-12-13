class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        if n < 2:
            return s
        out = list(s)
        # Map ('a'..'z', '0'..'9') -> chr(ord(ch) + d)
        for i in range(1, n, 2):
            out[i] = chr(ord(out[i - 1]) + ord(out[i]) - 48)
        return "".join(out)