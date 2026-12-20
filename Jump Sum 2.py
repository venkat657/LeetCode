'''
from functools import cache
class Solution:
    @cache
    def hop(self,currPos,currHops,nums):
        if(currPos>=len(nums)-1):
            return currHops
        else:
            minHop=len(nums)-1
            if(nums[currPos]==0):
                return len(nums)-1
            for i in range(1,nums[currPos]+1):
                minHop=min(minHop,self.hop(currPos+i,currHops+1,nums))
            return minHop
    def jump(self, nums: list[int]) -> int:
        currPos=0
        currHops=0
        if(len(nums)==1):
            return currHops
        return self.hop(currPos,currHops,tuple(nums))
'''
class Solution:
    def jump(self, nums: list[int]) -> int:
        dp = [-1 for i in range(len(nums))]
        def hop(currPos,currHops):
            if(currPos>=len(nums)-1):
                dp[-1]=0
                return currHops
            else:
                if(dp[currPos]!=-1):
                    return dp[currPos]+currHops
                minHop=len(nums)-1
                if(nums[currPos]==0):
                    return len(nums)-1
                for i in range(1,nums[currPos]+1):
                    minHop=min(minHop,hop(currPos+i,1))
                dp[currPos]=minHop
                return minHop+currHops
        currPos=0
        currHops=0
        if(len(nums)==1):
            return currHops
        return hop(currPos,currHops)
    
sol = Solution()
print(sol.jump([5,6,4,4,6,9,4,4,7,4,4,8,2,6,8,1,5,9,6,5,2,7,9,7,9,6,9,4,1,6,8,8,4,4,2,0,3,8,5]))