class Solution(object):
    def merge(self, nums1, m, nums2, n):
        # result = nums1[:m] + nums2[:n]
        # result.sort()
        # nums1[:]=result
        # print(nums1)
#time complexity = O(m+n)log(m+n)
#space complexity =O(m+n)
        i =m-1
        j=n-1
        k=m+n-1
        while i>=0 and j>=0:
            if nums1[i]>nums2[j]:
               nums1[k]=nums1[i]
               i-=1
            else:
                nums1[k]=nums2[j]
                j-=1
            k-=1
        while j >= 0:
             nums1[k] = nums2[j]
             j -= 1
             k -= 1
#time complexity = O(m+n)
#space complexity =O(1)
        
        
