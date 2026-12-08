
class Solution(object):
    def leastBricks(self, wall):

        freq = {}

        for row in wall:
            prefix = 0

            for brick in row[:-1]:
                prefix += brick

                freq[prefix] = freq.get(prefix, 0) + 1

        if not freq:
            return len(wall)

        return len(wall) - max(freq.values())
