class Solution(object):
    def numIslands(self, grid):
        """
        :type grid: List[List[str]]
        :rtype: int
        """
        rows = len(grid)
        cols =len(grid[0])
        count = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    count += 1
                    stack = [(r, c)]
                    while stack:
                        row, col = stack.pop()
                        if(row < 0 or row >= rows or
                           col < 0 or col >= cols or
                           grid[row][col] == "0" ):
                           continue 


                        grid[row][col]="0"
                        stack.append((row + 1,col))
                        stack.append((row - 1,col))
                        stack.append((row, col+1))
                        stack.append((row, col-1))
        return count                    

