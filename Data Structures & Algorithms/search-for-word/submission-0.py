class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        n = len(word)


        def backtrack(i, j, k):
            if k == n:
                return True

            if i < 0 or i >= len(board) or j < 0 or j >= len(board[0]) or word[k] != board[i][j]:
                return False

            tmp = board[i][j]
            board[i][j] = ' '

            if backtrack(i+1, j, k+1) or backtrack(i-1, j, k+1) or backtrack(i, j+1, k+1) or backtrack(i, j-1, k+1):
                return True

            board[i][j] = tmp

            return False



        for i in range(len(board)):
            for j in range(len(board[0])):
                if backtrack(i, j, 0):
                    return True

        return False