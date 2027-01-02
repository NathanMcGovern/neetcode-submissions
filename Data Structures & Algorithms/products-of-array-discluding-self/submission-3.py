class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre, suf, res= [1], [1], []

        # prefix list
        length = len(nums)
        for i in range(1,length):
            pre.append(nums[i-1]*pre[i-1])

        # suffix list
        for i in range(length-2, -1, -1):
            suf.append(nums[i+1]*suf[-1])

        # output
        for i in range(length):
            res.append(pre[i] * suf[length-1-i])

        return res
        
        
        
        
        
        
        
        
        
        # pre, suf, res= [1], [1], []

        # # prefix list
        # length = len(nums)
        # for i in range(1,length):
        #     pre.append(nums[i-1]*pre[i-1])

        # # suffix list
        # for i in range(length-2, -1, -1):
        #     suf.insert(0, nums[i+1]*suf[0])

        # # output
        # for i in range(length):
        #     res.append(pre[i] * suf[i])

        # return res