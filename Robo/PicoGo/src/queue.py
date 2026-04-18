"""
Micropython doesn't have the deque from collections class.
Therefore this queue class is needed as substitute.

DISCLAIMER:

Created with the help of ChatGPT.

"""

class Queue:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self.items.pop(0)

    def size(self):
        return len(self.items) # type: ignore