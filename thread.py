import threading
import queue

tasks = [
    {"id": 1, "text": "Python is easy"},
    {"id": 2, "text": "Artificial intelligence is powerful"},
    {"id": 3, "text": "Machine learning uses data"},
    {"id": 4, "text": "Deep learning uses neural networks"},
    {"id": 5, "text": "Generative AI creates content"}
]

task_queue = queue.Queue()

stack = []
results = []

lock = threading.Lock()

seen_ids = set()

for task in tasks:
    if not isinstance(task, dict):
        continue

    if "id" not in task or "text" not in task:
        continue

    if not isinstance(task["id"], int):
        continue

    if not isinstance(task["text"], str):
        continue

    if task["id"] in seen_ids:
        continue

    seen_ids.add(task["id"])
    task_queue.put(task)



def worker():

    while True:

        task = task_queue.get()

        if task is None:
            task_queue.task_done()
            break

        word_count = len(task["text"].split())

        result = {
            "id": task["id"],
            "text": task["text"],
            "words": word_count
        }

        with lock:
            stack.append(result)
            results.append(result)

        task_queue.task_done()


threads = []

for i in range(3):
    t = threading.Thread(target=worker)
    t.start()
    threads.append(t)



task_queue.join()



for i in range(3):
    task_queue.put(None)

task_queue.join()


for t in threads:
    t.join()



results.sort(key=lambda x: x["id"])

for r in results:
    print("Task", r["id"], ":", r["words"], "words")

print("Total completed tasks:", len(results))



print("\nUndo last completed task:")

with lock:

    if stack:
        last_task = stack.pop()

        results.remove(last_task)

        task_queue.put({
            "id": last_task["id"],
            "text": last_task["text"]
        })

        print("Task", last_task["id"], "moved back to queue.")

print("Completed tasks:", len(results))
print("Pending tasks:", task_queue.qsize())