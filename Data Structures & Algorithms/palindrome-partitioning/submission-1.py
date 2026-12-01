class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        curr = []

        n = len(s)

        def isPalindrome(word):
            return word == word[::-1]

        def backtrack(index):
            if index == n:
                res.append(curr[:])
                return

            for i in range(index, n):
                sub = s[index:i+1]
                if isPalindrome(sub):
                    curr.append(sub)
                    backtrack(i+1)
                    curr.pop()

        backtrack(0)

        return res