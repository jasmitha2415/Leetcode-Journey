class Solution(object):
    def nextPermutation(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        n = len(nums)

        l = n - 2

        while l >= 0 and nums[l] >= nums[l+1]:
            l -= 1

        if l >= 0:
            r = n - 1

            while nums[r] <= nums[l]:
                r -= 1

            nums[l], nums[r] = nums[r], nums[l]

        left = l + 1
        right = n - 1

        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1

# time complexity: O(n)
# space complexity: O(1)
