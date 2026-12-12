class Solution(object):
    def canMakeSubsequence(self, s, t):
        if len(s) > len(t):
            return False

        i = 0
        j = 0

        for ch in t:
            if j < len(s) and s[j] == ch:
                j += 1

            j = max(j, min(i + 1, len(s)))

            if i < len(s) and s[i] == ch:
                i += 1

        return j == len(s)
       