class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # pre, suf, res= [1], [1], []

        # # prefix list
        # length = len(nums)
        # for i in range(1,length):
        #     pre.append(nums[i-1]*pre[i-1])

        # # suffix list
        # for i in range(length-2, -1, -1):
        #     suf.append(nums[i+1]*suf[-1])

        # # output
        # for i in range(length):
        #     res.append(pre[i] * suf[length-1-i])

        # return res
        
        
        
        
        
        
        ### Neetcode Solution ####
        res = [1] * (len(nums))

        prefix = 1
        # make output list equal to the prefixes
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]

        postfix = 1
        # multiply prefixes in output list by suffixes
        for i in range(len(nums)-1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]

        return res