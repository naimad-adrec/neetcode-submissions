class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
      
        max_area = 0

        def get_island_area(r, c):
            if (r < 0 or r >= rows) or (c < 0 or c >= cols) or grid[r][c] == 0:
                return 0
            
            grid[r][c] = 0

            adjacent_area = get_island_area(r + 1, c) + get_island_area(r - 1, c) + get_island_area(r, c + 1) + get_island_area(r, c - 1)

            return 1 + adjacent_area

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1:
                    area = get_island_area(row, col)
                    max_area = max(max_area, area)
        
        return max_area
        