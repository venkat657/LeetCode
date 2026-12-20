import math
class Solution:
    def primeSubOperation(self, nums: list[int]) -> bool:
        primes = []
        def nearestVal(l,r, prev, curr):
            if l<=r:
                mid = (l+r)//2
                if curr-primes[mid]>prev:
                    return min(curr-primes[mid], nearestVal(mid+1,r,prev,curr))
                else:
                    return min(curr, nearestVal(l,mid-1, prev, curr))
            else:
                return curr
        def isPrime(n):
            for i in range(2,int(math.sqrt(n))+1):
                if n%i==0:
                    return False
            return True
        def checkIsIncreasing():
            for i in range(1,len(nums)):
                if nums[i] <= nums[i-1]:
                    return False
            return True
        if checkIsIncreasing():
            return True
        for i in range(2,max(nums)+1):
            if isPrime(i) or i==2:
                primes.append(i)
        minElem = min(nums)
        for i in range(len(nums)):
            minVal = 0 if i==0 else nums[i-1]
            nums[i] = nearestVal(0,len(primes)-1,minVal, nums[i])
            if i<len(nums)-1 and nums[i]>=nums[i+1]:
                return False
        return True
    
sol = Solution()
print(sol.primeSubOperation([2,2]))
