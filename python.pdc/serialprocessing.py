import time

def busy_task(n):
    """A function that simulates a time-consuming task."""
    print(f"Starting task {n}...")
    time.sleep(2)  # Simulate a 2-second delay
    print(f"Finished task {n}.")
    return n * 2

if __name__ == "__main__":
    start_time = time.time()
    results = []
    for i in range(5):
        results.append(busy_task(i))
    end_time = time.time()
    
    print("\nSerial execution complete.")
    print(f"Results: {results}")
    print(f"Total time taken: {end_time - start_time:.2f} seconds.") 
