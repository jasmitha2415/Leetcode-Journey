
       
        # res=[]
        # for i in range(n-k,n):
        #     res.append(nums[i])
        # for i in range(0,n-k):
        #     res.append(nums[i])
        # nums[:]=res
     #time complexity : O(n)
     #space complexity:O(n)
class Solution(object):

    def reverse(self, nums, left, right):
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1

    def rotate(self, nums, k):
        n = len(nums)
        k = k % n

        self.reverse(nums, 0, n-1)
        self.reverse(nums, 0, k-1)
        self.reverse(nums, k, n-1)
