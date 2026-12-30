class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        directions=[[-1,0],[1,0],[0,-1], [0,1]]
        r=len(grid)
        c=len(grid[0])
        q=deque()
        fresh=0
        for i in range(r):
            for j in range(c):
                if grid[i][j]==2:
                    q.append([i,j])
                elif grid[i][j]==1:
                    fresh+=1
        mins=0
        while q and fresh:
            l=len(q)
            for _ in range(l):
                i,j=q.popleft()
                for rr, cc in directions:
                    nr,nc=i+rr,j+cc
                    if nr<0 or nc<0 or nr==r or nc==c:
                        continue
                    if grid[nr][nc]==1:
                        grid[nr][nc]=2
                        q.append([nr,nc])
                        fresh-=1
            
            mins+=1
        if fresh:
            return -1
        else:
            return mins









        