class Solution:
    def findLHS(self, nums):
        mp = {}

        for num in nums:
            mp[num] = mp.get(num, 0) + 1

        ans = 0

        for num in mp:
            if num + 1 in mp:
                ans = max(ans, mp[num] + mp[num + 1])

        return ans
        # time complexity: O(n)
        # space complexity :O(n)
