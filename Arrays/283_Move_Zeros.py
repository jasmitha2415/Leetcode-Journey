class Solution(object):
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        # n = len(nums)
        # res =[0]*n
        # s=0
        # e=n-1
        # for i in range(n):
        #     if nums[i]!=0:
        #         res[s]=nums[i]
        #         s+=1
        #     else:
        #         e-=1
        # nums[:]=res

        n= len(nums)
        s=0
        for i in range(n):
            if nums[i]!=0:
                nums[s]=nums[i]
                s+=1
        for i in range(s,n):
            nums[i]=0
        
