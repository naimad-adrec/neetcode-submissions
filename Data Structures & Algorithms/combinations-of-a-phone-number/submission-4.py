class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []

        digit_to_chars = {
            '2':'abc',
            '3':'def',
            '4':'ghi',
            '5':'jkl',
            '6':'mno',
            '7':'pqrs',
            '8':'tuv',
            '9':'wxyz'}

        result = []
        combination = []

        def backtrack(i):
            if i >= len(digits):
                result.append(''.join(combination))
                return
            
            for char in digit_to_chars[digits[i]]:
                combination.append(char)
                backtrack(i + 1)
                combination.pop()

            return

        backtrack(0)

        return result
        