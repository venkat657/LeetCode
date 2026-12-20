#link: https://leetcode.com/problems/letter-combinations-of-a-phone-number/
class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        mapping = {'2':"abc", '3':"def", '4':"ghi", '5':"jkl", '6':"mno", '7':"pqrs", '8':"tuv", '9':"wxyz"}
        def findCombinations(pos, currentCombination):
            if(len(digits)<=pos):
                if(len(currentCombination)!=0):
                    output.append(currentCombination)
                return
            for i in mapping[digits[pos]]:
                findCombinations(pos+1, currentCombination+i)

        output=[]
        findCombinations(0, "")
        return output