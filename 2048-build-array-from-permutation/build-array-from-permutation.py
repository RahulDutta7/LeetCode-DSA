class Solution(object):
    def buildArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        length= len(nums)
        ans=[]
        for i in range(0, length):
            ans.append(nums[nums[i]])
        return ans
