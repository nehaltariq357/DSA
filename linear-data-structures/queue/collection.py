

from collections import deque

queue = deque()
# enqueue
queue.append("Ravi")
queue.append("Priya")
queue.append("My Order")
queue.append("Karan")
queue.append("Sneha")

print(queue)

# dequeue 

first = queue.popleft()
print(first)
print(queue)
print(queue[0])
print(len(queue))

