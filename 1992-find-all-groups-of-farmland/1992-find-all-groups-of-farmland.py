class Solution:
    def findFarmland(self, land):
        m = len(land)
        n = len(land[0])
        result = []

        for i in range(m):
            for j in range(n):

                if land[i][j] == 1:
                    r = i
                    c = j

                    # Find bottom row
                    while r < m and land[r][j] == 1:
                        r += 1

                    # Find right column
                    while c < n and land[i][c] == 1:
                        c += 1

                    # Store coordinates
                    result.append([i, j, r - 1, c - 1])

                    # Mark visited cells
                    for x in range(i, r):
                        for y in range(j, c):
                            land[x][y] = 0

        return result