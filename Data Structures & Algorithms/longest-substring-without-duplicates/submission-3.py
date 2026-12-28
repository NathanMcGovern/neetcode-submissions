class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 0
        longest = 0

        seen = set()
        """
        l = 1
        r = 1
        set = {p, w}
        longest = 2
        """
        while r < len(s):
            while s[r] in seen:
                seen.remove(s[l])
                l += 1
                

            seen.add(s[r])
            longest = max(longest, r-l+1)
            r += 1

        return longest
        