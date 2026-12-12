class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()

        a = nums[0]
        b = nums[1]
        c = nums[-2]
        d = nums[-1]

        x = 100000

        return max(
            a * b * x,
            c * d * x,
            -a * d * x
        )