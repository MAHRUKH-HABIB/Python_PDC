import time
from multiprocessing import Pool

def busy_task(n):
    """A function that simulates a time-consuming task."""
    print(f"Starting task {n}...")
    time.sleep(2)  # Simulate a 2-second delay
    print(f"Finished task {n}.")
    return n * 2

if __name__ == "__main__":
    start_time = time.time()
    
    # Create a Pool of worker processes
    with Pool() as pool:
        # Use the map function to apply busy_task to a list of numbers
        results = pool.map(busy_task, range(5))
        
    end_time = time.time()
    
    print("\nParallel execution complete.")
    print(f"Results: {results}")
    print(f"Total time taken: {end_time - start_time:.2f} seconds.")
