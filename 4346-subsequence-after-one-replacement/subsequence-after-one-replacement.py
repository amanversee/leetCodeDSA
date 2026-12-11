class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        if n > m:
            return False

        left = [-1] * n
        right = [m] * n

        j = 0
        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1

            if j == m:
                break

            left[i] = j
            j += 1

        if left[-1] != -1:
            return True

        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1

            if j < 0:
                break

            right[i] = j
            j -= 1

        for i in range(n):
            prefix = -1 if i == 0 else left[i - 1]
            suffix = m if i == n - 1 else right[i + 1]

            if (i == 0 or prefix != -1) and \
               (i == n - 1 or suffix != m):

                if suffix - prefix >= 2:
                    return True

        return False