import queue
import random
import time

request_queue = queue.Queue()
request_id = 1

def generate_request():
    global request_id
    request = f"Request #{request_id}"
    request_queue.put(request)
    print(f"Created: {request}")
    request_id += 1

def process_request():
    if not request_queue.empty():
        request = request_queue.get()
        print(f"Processing: {request}")
    else:
        print("The queue is empty. There are no requests to process.")


if __name__ == "__main__":
    print("Service center is running. Press Ctrl+C to exit.")
    try:
        while True:
            generate_request()
            time.sleep(random.uniform(0.5, 1.5))
            process_request()
            time.sleep(random.uniform(0.5, 1.5))
    except KeyboardInterrupt:
        print("\nProgram completed.")






