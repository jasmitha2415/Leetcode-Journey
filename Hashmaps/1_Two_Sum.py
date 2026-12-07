class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
       
        hashmap={}
        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in hashmap:
                return [hashmap[complement],i]
            hashmap[nums[i]]=i
# time complexity: O(n)
# space complexity:O(n)
        





# def twosum(nums,target):
#     hashmap={}
#     for i in range (len(nums)):
#         complement = target-nums[i]
#         if complement in hashmap:
#             return [hashmap[complement],i]
#         hashmap[nums[i]]=i
        
# nums =[2,7,11,15]
# target = 9
# result = twosum(nums,target)
# print(result) 
