class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        n = 0
        rows, cols = len(grid), len(grid[0])
        seen_tiles = set()

        def dfs(r, c):
            if (r, c) in seen_tiles or r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == '0':
                return False
            
            seen_tiles.add((r,c))
            
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

            return True

        for row in range(rows):
            for col in range(cols):
                if dfs(row, col):
                    n += 1
        
        return n
        