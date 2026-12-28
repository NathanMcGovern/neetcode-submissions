class Solution:
    def isPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s) - 1

        for i in range(len(s)):
            if not(48 <= ord(s[l]) <= 57 or 65 <= ord(s[l]) <= 90 or 97 <= ord(s[l]) <= 122):
                l += 1
            elif not(48 <= ord(s[r]) <= 57 or 65 <= ord(s[r]) <= 90 or 97 <= ord(s[r]) <= 122):
                r -= 1

            elif s[l].lower() != s[r].lower():
                return False
            
            else:
                l += 1
                r -= 1

        return True