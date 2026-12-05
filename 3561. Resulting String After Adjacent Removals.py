neighbor_before = {a: z for a, z in zip(ascii_lowercase, 'z' + ascii_lowercase)}
neighbor_after = {a: b for a, b in zip(ascii_lowercase, ascii_lowercase[1:] + 'a')}
neighbors = {a: z + b for a, z, b in zip(ascii_lowercase, 'z' + ascii_lowercase, ascii_lowercase[1:] + 'a')}

class Solution:


    def resultingString(self, s: str) -> str:
        prev_stack = []

        for c in s:
            if not prev_stack:
                prev_stack.append(c)
                continue

            abs_diff = abs(ord(c) - ord(prev_stack[-1]))
            if abs_diff == 1 or abs_diff == 25:
                prev_stack.pop()
            else:
                prev_stack.append(c)

        return ''.join(prev_stack)
        

    def resultingString(self, s: str) -> str:
        prev_stack = []

        for c in s:
            if not prev_stack:
                prev_stack.append(c)
                continue

            prev_c = prev_stack[-1]
            if prev_c == neighbor_before[c] or prev_c == neighbor_after[c]:
                prev_stack.pop()
            else:
                prev_stack.append(c)

        return ''.join(prev_stack)
        

    def resultingString(self, s: str) -> str:
        prev_stack = []

        for c in s:
            if prev_stack and prev_stack[-1] in neighbors[c]:
                prev_stack.pop()
            else:
                prev_stack.append(c)

        return ''.join(prev_stack)
        