"""# 🧩 Linked List Question Importance Breakdown
| #   | Problem                                               | Level  | Importance                 | Why It’s Asked                                                                           |
| --- | ----------------------------------------------------- | ------ | -------------------------- | ---------------------------------------------------------------------------------------- |
| 1️⃣ | **Reverse a Linked List (Iterative & Recursive)**     | ⭐⭐–⭐⭐⭐ | ✅ **Very Important**       | Tests your grasp of pointers, head movement, and logic flow. Classic FAANG/IBM favorite. |
| 2️⃣ | **Find Middle of Linked List (Fast & Slow Pointers)** | ⭐⭐     | ✅ **Important**            | Introduces the “two pointer” pattern, used in many other problems (cycle, palindrome).   |
| 3️⃣ | **Detect Cycle (Floyd’s Cycle Detection)**            | ⭐⭐⭐    | ✅ **Very Important**       | Classic problem. Core test for logical pointer handling and cycle detection.             |
| 4️⃣ | **Merge Two Sorted Linked Lists**                     | ⭐⭐     | ✅ **Important**            | Checks iteration logic and merging techniques; sometimes used in sorting algorithms.     |
| 5️⃣ | **Remove Nth Node from End**                          | ⭐⭐⭐    | ✅ **High Frequency**       | Combines “length tracking” + “two pointers.” Common in FAANG, Amazon, and IBM.           |
| 6️⃣ | **Palindrome Linked List**                            | ⭐⭐⭐    | ⚡ **Moderate**             | Builds on “find middle + reverse second half” concept. Great for logic flow mastery.     |
| 7️⃣ | **Intersection of Two Linked Lists**                  | ⭐⭐     | ⚡ **Moderate**             | Pointer redirection trick — not asked often, but very elegant problem.                   |
| 8️⃣ | **Add Two Numbers (like 342 + 465)**                  | ⭐⭐⭐⭐   | ✅ **Top-Tier Problem**     | Combines linked list logic + math + carry handling. Asked by LeetCode, Amazon, Google.   |
| 9️⃣ | **Flatten a Linked List**                             | ⭐⭐⭐⭐   | ⚠️ **Advanced**            | For strong candidates only. Rare but tests recursion + pointer depth.                    |
| 🔟  | **LRU Cache (Linked List + Hash Map)**                | ⭐⭐⭐⭐⭐  | ⚠️ **System Design-Level** | Combination of data structures — asked in senior or system-oriented rounds.              |
"""

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # ---------------- BASIC UTILITIES ----------------
    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    def print_list(self):
        curr = self.head
        while curr:
            print(curr.data, end=" -> ")
            curr = curr.next
        print("None")

    # ---------------- 1️⃣ REVERSE ----------------
    def reverse(self):
        prev = None
        curr = self.head
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        self.head = prev

    # ---------------- 2️⃣ DETECT CYCLE ----------------
    def has_cycle(self):
        slow = self.head
        fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        return False

    # ---------------- 3️⃣ REMOVE Nth FROM END ----------------
    def remove_nth_from_end(self, n):
        dummy = Node(0)
        dummy.next = self.head
        slow = fast = dummy

        # move fast ahead n steps
        for _ in range(n):
            if fast:
                fast = fast.next

        # move both until fast reaches end
        while fast and fast.next:
            slow = slow.next
            fast = fast.next

        # remove nth from end
        if slow.next:
            slow.next = slow.next.next

        self.head = dummy.next

    # ---------------- 4️⃣ ADD TWO NUMBERS ----------------
    @staticmethod
    def add_two_numbers(l1, l2):
        dummy = Node(0)
        curr = dummy
        carry = 0
        p, q = l1.head, l2.head

        while p or q or carry:
            x = p.data if p else 0
            y = q.data if q else 0
            total = x + y + carry

            carry = total // 10
            curr.next = Node(total % 10)
            curr = curr.next

            if p:
                p = p.next
            if q:
                q = q.next

        result = LinkedList()
        result.head = dummy.next
        return result

    # ---------------- 5️⃣ FIND MIDDLE ----------------
    def find_middle(self):
        slow = self.head
        fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow.data if slow else None

    # ---------------- 6️⃣ MERGE TWO SORTED LISTS ----------------
    @staticmethod
    def merge_sorted(l1, l2):
        dummy = Node(0)
        tail = dummy
        p, q = l1.head, l2.head

        while p and q:
            if p.data <= q.data:
                tail.next = p
                p = p.next
            else:
                tail.next = q
                q = q.next
            tail = tail.next

        tail.next = p if p else q

        result = LinkedList()
        result.head = dummy.next
        return result

# Create two lists
l1 = LinkedList()
for i in [2, 4, 3]:  # represents number 342
    l1.append(i)

l2 = LinkedList()
for i in [5, 6, 4]:  # represents number 465
    l2.append(i)

print("Original List 1:")
l1.print_list()

print("Original List 2:")
l2.print_list()

# 1️⃣ Reverse
print("\nReversed List 1:")
l1.reverse()
l1.print_list()

# 2️⃣ Detect Cycle (no cycle here)
print("\nHas Cycle:", l1.has_cycle())

# 3️⃣ Remove 2nd from end
print("\nAfter Removing 2nd Node from End:")
l1.remove_nth_from_end(2)
l1.print_list()

# 4️⃣ Add Two Numbers
print("\nSum of Lists (342 + 465):")
sum_list = LinkedList.add_two_numbers(l1, l2)
sum_list.print_list()

# 5️⃣ Find Middle
print("\nMiddle of List 2:", l2.find_middle())

# 6️⃣ Merge Two Sorted Lists
sorted1 = LinkedList()
for i in [1, 3, 5]:
    sorted1.append(i)

sorted2 = LinkedList()
for i in [2, 4, 6]:
    sorted2.append(i)

merged = LinkedList.merge_sorted(sorted1, sorted2)
print("\nMerged Sorted List:")
merged.print_list()
