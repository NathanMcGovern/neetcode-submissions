class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        return res
        #string = ""
        # string = str(len(strs))
        # for s in strs:
        #     s = str(len(s)) + s
        #     string = string + s

        # return string

    # 3#cat4#dogs
        
    def decode(self, s: str) -> List[str]:
        
        res, i = [], 0

        while i<len(s):
            j = i
            while s[j] != "#":
                j+=1
            length = int(s[i:j])
            res.append(s[j + 1: j+1+length])
            i = j + 1 + length
        return res
        # i = 0
        # n = int(s[i])
        # strs = []

        
        # for i in range(n):
        #     m = int(s[i+1])
        #     temp = ""
        #     for j in range(m):
        #         i += 1
        #         temp = temp + s[i]
        #     strs.append(temp)
            


