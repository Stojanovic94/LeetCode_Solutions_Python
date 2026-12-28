class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * n

        # Mark each working bulb's [i - v, i + v] coverage range
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                if right + 1 < n:
                    diff[right + 1] -= 1

        # Sweep with a running sum and count bulbs for unlit runs
        coverage = 0
        dark_len = 0
        added = 0

        for delta in diff:
            coverage += delta
            if coverage == 0:
                dark_len += 1
            else:
                added += (dark_len + 2) // 3
                dark_len = 0

        # Flush any trailing unlit segment
        added += (dark_len + 2) // 3
        return added
