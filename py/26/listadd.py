'''
You are given two linked lists representing two non-negative numbers. The digits are stored in reverse order and each of their nodes contain a single digit. Add the two numbers and return it as a linked list.

Input: (2 -> 4 -> 3) + (5 -> 6 -> 4)

Output: 7 -> 0 -> 8

    342 + 465 = 807
Make sure there are no trailing zeros in the output list

So, 7 -> 0 -> 8 -> 0 is not a valid response even though the value is still 807
'''

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def build(digits):
    dummy = ListNode()
    tail = dummy
    for d in digits:
        tail.next = ListNode(d)
        tail = tail.next
    return dummy.next


def show(node):
    vals = []
    while node:
        vals.append(str(node.val))
        node = node.next
    return " -> ".join(vals)


l1 = build([2, 4, 3, 9])   # 342
l2 = build([5, 6, 4, 1])   # 465

print(show(l1))   # 2 -> 4 -> 3
print(show(l2))   # 5 -> 6 -> 4

def add_two_numbers(l1, l2):
    result = ListNode(0, None)
    if l1 is None and l2 is None:
        return result
    
    carry = 0
    pos = result
    while(l1 or l2 or carry != 0):
        v1, v2 = 0, 0
       
        if l2 is not None:
            v2 = l2.val
            l2 = l2.next
            
        if l1 is not None:
            v1 = l1.val
            l1 = l1.next
            
        tot = carry + v1 + v2

        pos.val = tot % 10
        carry = tot // 10 
       
        if l1 or l2 or carry != 0:
            pos.next = ListNode(0, None)
            pos = pos.next
            
    return result

print(show(add_two_numbers(l1, l2)))
