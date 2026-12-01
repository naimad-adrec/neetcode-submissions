class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        
        def backtrack(open_n, closed_n, paren):
            if open_n == closed_n == n:
                result.append(''.join(paren))
                return
            
            if open_n != n:
                paren.append('(')
                backtrack(open_n + 1, closed_n, paren)
                paren.pop()

            if closed_n < open_n:
                paren.append(')')
                backtrack(open_n, closed_n + 1, paren)
                paren.pop()

            return
        
        backtrack(0, 0, [])

        return result
        