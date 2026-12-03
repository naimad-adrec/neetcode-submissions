class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        word = word.lower()

        def contains_word(r, c, i):
            if i >= len(word):
                return True
            elif (r, c) in seen_chars or min(r, c) < 0 or r >= rows or c >= cols or board[r][c].lower() != word[i]:
                return False
            
            i += 1

            seen_chars.add((r, c))
            result = contains_word(r + 1, c, i) or contains_word(r - 1, c, i) or contains_word(r, c + 1, i) or contains_word(r, c - 1, i)
            seen_chars.remove((r, c))

            return result

        for row in range(rows):
            for col in range(cols):
                seen_chars = set()
                if contains_word(row, col, 0):
                    return True
        
        return False
        