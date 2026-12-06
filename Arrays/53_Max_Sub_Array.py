class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
    # kadane's Algorithm
        ms=nums[0]
        cs=nums[0]
        for i in range(1,len(nums)):
            cs=max(nums[i],cs+nums[i])
            ms=max(cs,ms)
        return ms
    # time complexity:O(n)
    #space complexity:O(1)

     # Brutal force Approch
    #     max_sum = float("-inf")
    #     for i in range(len(nums)):
    #        curr_sum=0
    #        for  j in range(i,len(nums)):
    #         curr_sum+=nums[j]
    #         max_sum=max(curr_sum,max_sum)
    #     return max_sum
            

        
