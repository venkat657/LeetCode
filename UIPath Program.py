# s1 = "Ball" s2 = "?all" => true
# s1 = "Ball" s2 = "B**l*" => true
# s1 = "abcd" s2 = "ab?e" => false

# l1, r1 -> left pointer and right pointer of s1
# l2, r2 -> "    " of s2

# ball, ?all    #ball, ?cll
# s1 = "Ball" s2 = "B**l*" => true
# s1 = "abcd" s2 = "ab?e" => false
# s1 = "Ball" s2 = "B**l*l" => true
# s1 = "abdefcd", s2 = "ab**************cd" => true #7,5
# Best case -> Happy flow ->everything is equal -> O(min(a,b)) a-> length of s1 and b-> length of s2
# space complexity -> O(max(a,b)) / O(a+b)
# s1 = "abdefcd", s2 = "ab*?*??cd" => true  7,9
# ba*a?  baaabab
def canBeMatched(s1,s2):
    l1,l2=0,0
    while(l1<len(s1) and l2<len(s2)):
        if(s1[l1]!=s2[l2] and s2[l2] not in ("?","*")):
            return False
        if(s2[l2]=="*"):
            while(l2<len(s2) and s2[l2]=="*"):
                l2+=1
            if(l2>=len(s2)):
                return True
            elif(s2[l2]!="?"):
                currentChar = s2[l2]
                while(l1<len(s1) and s1[l1]!=currentChar):
                    l1+=1 
                if(l1>=len(s1)): 
                    return False
        l1+=1 
        l2+=1
    return True
        


s1,s2 = input().split()
print(canBeMatched(s1,s2))



'''
points about algorithm
* ignore "?" inequality
* Use pointers from left for both s1 and s2 and compare
* If we encounter "*" , iterate through s1 until s2's next non asterisk character and s1's iterated character match

# s1 = "Ball" s2 = "B*l*" => true
# s1 = "Ball" s2 = "B**l*" => true
# s1 = "Ball" s2 = "***B*l*" => true

'''
