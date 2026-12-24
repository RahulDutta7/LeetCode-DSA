class NumArray(object):

    def __init__(self, nums):
        """
        :type nums: List[int]
        """
        a=nums[0]
        self.prefix=[]
        self.prefix.append(nums[0])
        for i in range(1,len(nums)):
            total= a+nums[i]
            a=total
            self.prefix.append(total)

    def sumRange(self, left, right):
        """
        :type left: int
        :type right: int
        :rtype: int
        """
        if left == 0:
            return self.prefix[right]
        else:
            sumRange=self.prefix[right]-self.prefix[left-1]
            return sumRange


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)