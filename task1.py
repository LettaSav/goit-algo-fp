class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        # Add a new node with the given data at the end of the list
        if not self.head:
            self.head = Node(data)
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = Node(data)

    def reverse(self):
        # Reverse the linked list by changing the direction of the links between nodes
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    def _split_list(self, head):
        # Split the list into two halves; return heads of left and right halves
        if not head or not head.next:
            return head, None
        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        mid = slow.next
        slow.next = None
        return head, mid

    def _merge_sorted_lists(self, left, right):
        # Merge two sorted linked lists into one sorted list
        dummy = Node(0)
        tail = dummy

        while left and right:
            if left.data <= right.data:
                tail.next = left
                left = left.next
            else:
                tail.next = right
                right = right.next
            tail = tail.next

        # Attach remaining nodes
        tail.next = left or right
        return dummy.next

    def _merge_sort(self, head):
        # Recursively sort the linked list using merge sort
        if not head or not head.next:
            return head

        # Split the list into two halves
        left, right = self._split_list(head)

        # Recursively sort both halves
        left = self._merge_sort(left)
        right = self._merge_sort(right)

        # Merge the sorted halves
        return self._merge_sorted_lists(left, right)

    def sort(self):
        # Sort the entire linked list
        self.head = self._merge_sort(self.head)

    @staticmethod
    def merge_two_sorted_lists(list1, list2):
        # Merge two already sorted linked lists into a new sorted linked list
        merged = LinkedList()
        merged.head = LinkedList._merge_sorted_lists_static(list1.head, list2.head)
        return merged

    @staticmethod
    def _merge_sorted_lists_static(left, right):
        # Static helper to merge two sorted lists without an instance
        dummy = Node(0)
        tail = dummy

        while left and right:
            if left.data <= right.data:
                tail.next = left
                left = left.next
            else:
                tail.next = right
                right = right.next
            tail = tail.next

        # Attach remaining nodes
        tail.next = left or right
        return dummy.next

    def __str__(self):
        # Return a string representation of the list for printing
        nodes = []
        current = self.head
        while current:
            nodes.append(str(current.data))
            current = current.next
        return " - ".join(nodes) if nodes else "None"


# Create first list
list1 = LinkedList()
for val in [3, 1, 4]:
    list1.append(val)

# Create second list
list2 = LinkedList()
for val in [2, 5, 6]:
    list2.append(val)

print("List 1:", list1)  
print("List 2:", list2)  

# Sort both lists
list1.sort()
list2.sort()

print("Sorted List 1:", list1)  
print("Sorted List 2:", list2)  

# Merge them
merged_list = LinkedList.merge_two_sorted_lists(list1, list2)
print("Merged List:", merged_list)  

# Reverse the result
merged_list.reverse()
print("Reversed Merged List:", merged_list) 
