class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count = 0
        mxm = 0
        tmp = 0
        for i in nums:
            if i == 0:
                count = 0
            else:
                count = count + 1
                tmp = count
                if tmp > mxm:
                    mxm = tmp
        return mxm
                
        