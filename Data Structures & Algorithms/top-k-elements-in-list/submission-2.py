class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
         # fill hash map with num freqs
        for n in nums:
            freq[n] = 1 + freq.get(n, 0)
        # for i in freq.keys():
        #     print(i, freq[i])
        
        k_freq = []
        # iterate k times
        # add highest element then remove before next iteration
        for i in range(k):
            maxx = 0
            key = ''
            for j in freq.keys():
                if freq[j] > maxx:
                    maxx = freq[j]
                    key = j
            k_freq.append(key)
            del freq[key]

        return k_freq
        