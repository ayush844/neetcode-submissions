class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        curr = []

        n = len(nums)

        def helper(index, remaining):

            if remaining == 0:
                res.append(curr[:])
                return

            if remaining < 0 or index >= n:
                return

            for i in range(index, n):
                curr.append(nums[i])
                helper(i, remaining-nums[i])
                curr.pop()

        helper(0, target)

        return res