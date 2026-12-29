class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {}

        for s in strs:
            freq = [0] * 26
            for c in s:
                
                    freq[ord(c)-ord('a')] += 1
               
            if tuple(freq) in hashmap:
                hashmap[tuple(freq)].append(s)
            else: 
                hashmap[tuple(freq)] = [s]

        return list(hashmap.values())


