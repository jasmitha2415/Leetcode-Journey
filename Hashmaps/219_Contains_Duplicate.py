
class Solution:
    def containsNearbyDuplicate(self, nums, k):
        hashmap = {}

        for i in range(len(nums)):
            if nums[i] in hashmap:
                AD = abs(hashmap[nums[i]] - i)

                if AD <= k:
                    return True

            hashmap[nums[i]] = i

        return False





# def containsduplicate(nums,k):
#     hashmap={}
#     for i in range(len(nums)):
#         if nums[i] in hashmap:
#             AD = abs(hashmap[nums[i]]-i)
#             if AD <= k:
#                 return True
            
#         hashmap[nums[i]]=i
#     return False
           
# nums=[1,2,3,1]
# k=3
# result=containsduplicate(nums,k)
# print(result)
