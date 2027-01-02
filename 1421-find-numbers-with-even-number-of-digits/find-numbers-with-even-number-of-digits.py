import math
class Solution(object):
    def findNumbers(self, nums):
        c=0
        for i in nums:
            d = math.floor(math.log10(i))+1
            if d % 2==0:
                c+=1
        return c 