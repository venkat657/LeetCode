# Definition for singly-linked list.
class ListNode:
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next
class Solution:
    def reorderList(self, head) -> None:
        """
        Do not return anything, modify head in-place instead.
        """

        """
        #least efficient approach
        stack=[]
        fullPointer=head
        slowPointer=head
        index=0
        slowIndex=0
        while(fullPointer):
            stack.append((fullPointer,index))
            index+=1
            fullPointer = fullPointer.next
        while(True):
            nextNode,nodeIndex = stack.pop()
            if(nodeIndex<=slowIndex):
                break
            actualNextNode = slowPointer.next
            slowPointer.next,slowPointer.next.next = nextNode, actualNextNode
            slowPointer=slowPointer.next.next
            slowIndex+=1
        """
        """
        # slightly better approach
        stack=[]
        fullPointer=head
        slowPointer=head
        index=0
        slowIndex=0
        while(fullPointer):
            stack.append((fullPointer,index))
            index+=1
            fullPointer = fullPointer.next
        while(True):
            nextNode,nodeIndex = stack.pop()
            if(nodeIndex<=slowIndex):
                slowPointer.next = None
                break
            actualNextNode = slowPointer.next
            slowPointer.next= nextNode
            slowPointer.next.next=actualNextNode
            slowPointer=slowPointer.next.next
            slowIndex+=1
        """
        # most optimal approach
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        second = slow.next
        prev = slow.next = None
        while second:
            temp = second.next
            second.next = prev
            prev = second
            second = temp
        first, second = head, prev
        while second:
            tmp1,tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            second = tmp2
            first = tmp1
    
inputCount = int(input("Enter the number of elements in the linkedList"))
inputList = []
for i in range(inputCount):
    inputList.append(int(input()))
headNode=ListNode(inputList[-1])
inputList.pop()
while(len(inputList)>0):
    currNode=ListNode(inputList[-1])
    currNode.next = headNode
    headNode = currNode
    inputList.pop()
sol = Solution()
sol.reorderList(headNode)
while(headNode):
    print(headNode.val, end=" ")
    headNode = headNode.next
