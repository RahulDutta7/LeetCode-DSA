class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        arr = []
        j = 0

        for i in range(len(nums)):
            c = 0
            for j in range(len(nums)):
                if nums[j] < nums[i]:
                    c += 1
            arr.append(c)
        return arr