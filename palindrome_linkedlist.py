class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        stack=[]
        curr=head
        while curr:
            stack.append(curr.val)
            curr=curr.next
        if stack==stack[::-1]:
            return True
        return False