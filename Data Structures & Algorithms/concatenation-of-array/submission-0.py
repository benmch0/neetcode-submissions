class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = []
        k = 0
        for i in nums:
            ans.append(i)
            k += 1
        return ans + ans
