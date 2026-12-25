class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        answer=[]
        p=1
        for i in range(len(nums)):
            answer.append(p)
            p=p*nums[i]
        suffix_product= 1
        for i in range(len(nums)-1, -1,-1):
            answer[i]*=suffix_product
            suffix_product=suffix_product*nums[i]
        return answer
            

        