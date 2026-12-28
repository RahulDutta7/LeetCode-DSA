class Solution(object):
    def subarraySum(self, nums, k):
        total = 0
        c=0
        seen = {0:1}
        for i in nums:
            total += i
            c += seen.get(total-k,0)
            seen[total] = seen.get(total,0) + 1
        return c

        