import heapq
class Solution:
    def findSafeWalk(self, grid: list[list[int]], health: int) -> bool:
        heap = []
        m,n = len(grid), len(grid[0])
        dir = [(0,1),(0,-1),(-1,0),(1,0)]
        heapq.heappush(heap,(-health,(0,0)))
        visitSet = set()
        #visitSet.add((health,0,0))
        while heap:
            h,src = heapq.heappop(heap)
            h = -h
            visitSet.add((h,src[0],src[1]))
            h-=grid[src[0]][src[1]]
            if h<1:
                continue
            if (src[0],src[1]) == (m-1, n-1):
                return True
            for r,c in dir:
                if 0<=src[0] + r<=len(grid)-1 and 0<=src[1]+c<=len(grid[0])-1:
                    if (h,r+src[0],c+src[1]) not in visitSet:
                        heapq.heappush(heap,(-h,(r+src[0],c+src[1])))
        return False
    


sol = Solution()
print(sol.findSafeWalk([[1,0,0,1,0,0,0,0,1,1,1,1,0,1,1,1],[1,1,0,0,1,1,1,0,0,0,1,1,1,1,0,0],[1,0,0,1,1,0,0,1,0,1,0,1,0,1,1,0],[1,1,0,1,0,0,1,0,0,0,0,1,0,0,0,0],[1,0,0,1,1,0,1,1,1,1,0,0,1,0,1,1],[0,1,0,0,1,1,0,1,1,0,0,1,0,0,1,0],[0,0,0,0,0,1,1,0,0,0,0,1,1,0,1,0],[0,1,0,1,1,0,1,0,0,0,0,0,0,0,1,1],[0,1,1,1,1,0,0,1,1,1,1,1,0,1,1,0]], 17))