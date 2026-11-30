class Solution:
    def minKnightMoves(self, x: int, y: int) -> int:
        seen = set()

        x, y = abs(x), abs(y)

        def bfs(cur_x, cur_y, moves):
            dirs = [(1, 2), (2, 1), (2, -1), (1, -2),
                   (-1, -2), (-2, -1), (-2, 1), (-1, 2)]

            if x == 0 and y == 0:
                return 0

            q = deque()
            q.append((cur_x, cur_y, moves))
            seen.add((cur_x, cur_y))

            while q:
                new_x, new_y, new_moves = q.popleft()

                for dx, dy in dirs:
                    nx, ny = new_x + dx, new_y + dy

                    if nx == x and ny == y:
                        return new_moves + 1

                    if (nx, ny) not in seen and nx >= -2 and ny >= -2:
                        seen.add((nx, ny))
                        q.append((nx, ny, new_moves + 1))

        return bfs(0, 0, 0)