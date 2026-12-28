class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        vals = {}

        for n in range(len(nums)):
            if target-nums[n] in vals:
                return [vals[target-nums[n]], n]
            
            vals[nums[n]] = n

            

        """
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]

        return [0,0]
        """