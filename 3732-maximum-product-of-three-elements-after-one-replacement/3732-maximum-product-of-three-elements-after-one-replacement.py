class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()
        a, b = nums[0], nums[1]
        c, d = nums[-2], nums[-1]

        x = 100000

        return max(a*b*x, c*d*x, -a*d*x)
        