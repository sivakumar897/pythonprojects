import random

class Maze:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.maze = [['#'] * (cols * 2 + 1) for _ in range(rows * 2 + 1)]
        self._generate()

    def _generate(self):
        visited = [[False] * self.cols for _ in range(self.rows)]

        def dfs(r, c):
            visited[r][c] = True
            self.maze[r*2+1][c*2+1] = ' '

            directions = [(0,1),(1,0),(0,-1),(-1,0)]
            random.shuffle(directions)

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < self.rows and 0 <= nc < self.cols and not visited[nr][nc]:
                    self.maze[r*2+1+dr][c*2+1+dc] = ' '
                    dfs(nr, nc)

        dfs(0, 0)
    def solve(self):
        from collections import deque

        start = (1, 1)
        end = (self.rows*2-1, self.cols*2-1)

        queue = deque([start])
        visited = set([start])
        parent = {}

        while queue:
            r, c = queue.popleft()

            if (r, c) == end:
                break

            for dr, dc in [(0,1),(1,0),(0,-1),(-1,0)]:
                nr, nc = r+dr, c+dc
                if (0 <= nr < len(self.maze) and 
                    0 <= nc < len(self.maze[0]) and
                    self.maze[nr][nc] == ' ' and
                    (nr, nc) not in visited):

                    queue.append((nr, nc))
                    visited.add((nr, nc))
                    parent[(nr, nc)] = (r, c)

        # Backtrack path
        cur = end
        while cur != start:
            r, c = cur
            self.maze[r][c] = '.'
            cur = parent[cur]

        self.maze[start[0]][start[1]] = 'S'
        self.maze[end[0]][end[1]] = 'E'

def display(self):
    for row in self.maze:
        print("".join(row))

if __name__ == "__main__":
    maze = Maze(8, 8)
    maze.solve()
    maze.display()