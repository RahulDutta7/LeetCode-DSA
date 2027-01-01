class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        dict={}
        nums1=nums[:]
        nums1.sort()
        arr=[]
        for i in range(len(nums1)):
            if nums1[i] not in dict:
                dict[nums1[i]]=i
        for j in nums:
            arr.append(dict[j])
        return arr