"""
    Week 4 Assignment
    Sachin Karki
    Satish Penmatsa
    2025 Fall - Algorithms and Data Structures (MSCS-532-M80) - Full Term
    University of the Cumberland – Kentucky
"""

# Main Class
class MaxHeapPriority:

    def __init__(self):
        self.heap = []
        self.position = {}

    @staticmethod
    def parent(i):
        return (i - 1) // 2

    @staticmethod
    def left(i):
        return 2 * i + 1

    @staticmethod
    def right(i):
        return 2 * i + 2

    def _bubble_up(self, i):
        while i > 0 and self.heap[self.parent(i)].priority < self.heap[i].priority:
            p = self.parent(i)
            self._swap(i, p)
            i = p

    def _bubble_down(self, i):
        n = len(self.heap)
        while True:
            l = self.left(i)
            r = self.right(i)
            largest = i
            if l < n and self.heap[l].priority > self.heap[largest].priority:
                largest = l
            if r < n and self.heap[r].priority > self.heap[largest].priority:
                largest = r
            if largest == i:
                break
            self._swap(i, largest)
            i = largest

    def _swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
        self.position[self.heap[i].task_id] = i
        self.position[self.heap[j].task_id] = j

    def insert(self, tasks):
        self.heap.append(tasks)
        index = len(self.heap) - 1
        self.position[tasks.task_id] = index
        self._bubble_up(index)

    def extract_max(self):
        if not self.heap:
            return None
        max_task = self.heap[0]
        last = self.heap.pop()
        if self.heap:
            self.heap[0] = last
            self.position[last.task_id] = 0
            self._bubble_down(0)
        del self.position[max_task.task_id]
        return max_task

    def change_priority(self, task_id, new_priority):
        if task_id not in self.position:
            return
        i = self.position[task_id]
        old_priority = self.heap[i].priority
        self.heap[i].priority = new_priority
        if new_priority > old_priority:
            self._bubble_up(i)
        else:
            self._bubble_down(i)

    def is_empty(self):
        return len(self.heap) == 0

# Initialization Class
class Tasks:
    def __init__(self, task_id, priority, arrival_time, deadline):
        self.task_id = task_id
        self.priority = priority
        self.arrival_time = arrival_time
        self.deadline = deadline

# Run Here
if __name__ == "__main__":

    pq = MaxHeapPriority()

    tasks = [
        Tasks(1, 5, 0, 20),
        Tasks(2, 6, 1, 13),
        Tasks(3, 2, 2, 15),
        Tasks(4, 1, 3, 12),
        Tasks(5, 3, 5, 10),
        Tasks(6, 3, 6, 10),
        Tasks(7, 5, 7, 9),
        Tasks(8, 1, 8, 9)
    ]
    for i in tasks:
        pq.insert(i)
    pq.change_priority(2, 1)
    print("\nProcessed tasks:\n")
    while not pq.is_empty():
        task = pq.extract_max()
        print(f"Task {task.task_id} (Priority: {task.priority}, Deadline: {task.deadline})\n")
