class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid)

        def bfs(r, c, dist):
            q = deque()
            q.append((r, c, dist))

            if grid[r][c] == 1 or grid[n - 1][n - 1] == 1:
                return -1

            if n == 1:
                return 1
            grid[r][c] = 1


            while q:
                cur_r, cur_c, dist = q.popleft()

                dirs = [(0, 1), (1, 0), (-1, 1), (-1, -1), (0, -1), (1, 1), (-1, 0), (1,-1)]

                for dc, dr in dirs:
                    nr, nc = cur_r + dr, cur_c + dc

                    if 0 <= nr < n and 0 <= nc < n:
                        if grid[nr][nc] == 0:
                            if nr == n - 1 and nc == n - 1:
                                return dist + 1

                            grid[nr][nc] = 1
                            q.append((nr, nc, dist + 1))

            return -1

        
        return bfs(0, 0, 1)