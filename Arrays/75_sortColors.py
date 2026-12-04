class Solution(object):
    def sortColors(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        low =0
        mid =0
        high =len(nums)-1
        while mid <= high:
            if nums[mid]==0:
                nums[low],nums[mid]=nums[mid],nums[low]
                low+=1
                mid+=1
            elif nums[mid]==1:
                mid+=1
            else:
                nums[high],nums[mid]=nums[mid],nums[high]
                high-=1
        return nums























        # n = len(nums)
        # for i in range(n):
        #     for j in range(0,n-i-1):
        #         if nums[j] >nums[j+1]:
        #             nums[j] ,nums[j+1]=nums[j+1],nums[j]
        # return nums
        # bubblesort tc:O(n^2) sc:O(1)

        # if len(nums) <= 1:
        #     return nums

        # mid = len(nums) // 2

        # left = nums[:mid]
        # right = nums[mid:]

        # self.sortColors(left)
        # self.sortColors(right)

        # result = []
        # i = 0
        # j = 0

        # while i < len(left) and j < len(right):

        #     if left[i] <= right[j]:
        #         result.append(left[i])
        #         i += 1
        #     else:
        #         result.append(right[j])
        #         j += 1

        # result.extend(left[i:])
        # result.extend(right[j:])

        # nums[:] = result
    # mergersort tc:O(nlognn ) sc:O(N)

        # zeros , ones ,twos =[],[],[]
        # for num in nums:
        #     if num==0:
        #         zeros.append(num)
        #     elif num==1:
        #         ones.append(num)
        #     else:
        #         twos.append(num)
        # nums[:]=zeros+ones+twos
        # return nums
# Dutch Flag Alogorithm Tc: O(n) ,Sc: O(1)
