class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        freq = {}

        for i in nums:
            if i in freq:
                freq[i] += 1
            else: 
                freq[i] = 1

        key = next((k for k, v in freq.items() if v == 1), 0)
        return key