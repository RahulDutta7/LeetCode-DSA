class Solution(object):
    def largestAltitude(self, gain):
        """
        :type gain: List[int]
        :rtype: int
        """
        length = len(gain)
        total=0
        a=0
        arr=[]
        arr.insert(0, a)
        for i in range(0, length):
            total=a+gain[i]
            a=total
            arr.append(total)
        length1=len(arr)
        print(arr)
        largest= max(arr)
        return largest
            


