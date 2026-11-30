class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        curr = []
        n = len(nums)

        def helper(index):
            res.append(curr[:])
            
            for i in range(index, n):
                curr.append(nums[i])
                helper(i+1)
                curr.pop()

        helper(0)

        return res