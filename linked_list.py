class Node:
  def __init__(self, data):
    self.data = data
    self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:                 # Empty list
            self.head = new_node
            return
        current = self.head
        while current.next:               # Move till last node
            current = current.next
        current.next = new_node

    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    def search(self, key):
        current = self.head
        while current:
            if current.data == key:
                return True
            current = current.next
        return False

    def delete_by_val(self, val):
        if self.head is None:
            return
        
        if self.head.data == val:
            self.head = self.head.next
            return
        
        current = self.head
        while current.next and current.next.data != val:
            current = current.next
        
        if current.next:
            current.next = current.next.next

    def update_by_pos(self, index, val):
        current = self.head
        i = 0
        while current:
            if i == index:
                current.data = val
                return
            current = current.next
            i += 1

# ✅ Test the LinkedList
my_list = LinkedList()
my_list.append("A")
my_list.append("B")
my_list.append("C")
my_list.append("D")

print("Original List:")
my_list.print_list()

# Search
print("\nSearching for 'B':", my_list.search("B"))  # True

# Delete 'B'
my_list.delete_by_val("B")
print("After deleting 'B':")
my_list.print_list()  # A -> C -> D -> None

# Update position 1 (C -> Z)
my_list.update_by_pos(1, "Z")
print("After updating index 1 to 'Z':")
my_list.print_list()  # A -> Z -> D -> None

# Possible output
Original List:
A -> B -> C -> D -> None

Searching for 'B': True
After deleting 'B':
A -> C -> D -> None
After updating index 1 to 'Z':
A -> Z -> D -> None
