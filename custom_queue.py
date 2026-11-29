import random


class Queue:
    """A FIFO (first-in, first-out) queue backed by a Python list."""

    def __init__(self):
        self.items = []

    def enqueue(self, item):
        """Add an item to the end of the queue."""
        self.items.append(item)

    def dequeue(self):
        """Remove and return the item at the front; None if the queue is empty."""
        if self.is_empty():
            return None
        return self.items.pop(0)

    def peek(self):
        """Return the item at the front without removing it; None if empty."""
        if self.is_empty():
            return None
        return self.items[0]

    def is_empty(self):
        """Return True if the queue has no items."""
        return len(self.items) == 0

    def select_and_announce_winner(self):
        """
        Randomly selects a winner from the queue.
        Dequeues all items up to and including the winner.
        Returns the name of the winning customer (None if the queue is empty).

        Approach: pick a random position i (0 = front). Everyone ahead of the
        winner plus the winner is i + 1 people, so dequeue i + 1 times; the
        last person removed is the winner. Customers behind the winner stay.
        """
        if self.is_empty():
            return None

        winner_index = random.randrange(len(self.items))
        winner = None
        for _ in range(winner_index + 1):
            winner = self.dequeue()
        return winner


if __name__ == "__main__":
    queue = Queue()
    for n in range(1, 21):
        queue.enqueue(f"Customer #{n}")

    print(f"Queue before raffle ({len(queue.items)}): {queue.items}")
    winner = queue.select_and_announce_winner()
    print(f"Winner: {winner}")
    print(f"Queue after raffle  ({len(queue.items)}): {queue.items}")