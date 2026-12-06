class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if len(digits) == 0:
            return []
            
        digit_to_chars = {
            '2':['a', 'b', 'c'],
            '3':['d', 'e', 'f'],
            '4':['g', 'h', 'i'],
            '5':['j', 'k', 'l'],
            '6':['m', 'n', 'o'],
            '7':['p', 'q', 'r', 's'],
            '8':['t', 'u', 'v'],
            '9':['w', 'x', 'y', 'z']}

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
        