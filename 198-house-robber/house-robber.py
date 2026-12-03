class Solution(object):
    def rob(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        prev2 = 0
        prev1 = 0

        for money in nums:
            curr = max(prev1, money + prev2)

            prev2 = prev1
            prev1 = curr

        return prev1
        