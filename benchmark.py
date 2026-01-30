import time
from bubble_sort import bubble_sort

def main():
    # Create a reverse-sorted array (worst case for bubble sort)
    data_size = 1000
    test_data = list(range(data_size, 0, -1))
    
    # Run multiple iterations to make measurement robust
    iterations = 50
    
    print(f"Benchmarking Bubble Sort")
    print(f"Array size: {data_size}")
    print(f"Iterations: {iterations}")
    
    start_time = time.time()
    
    for i in range(iterations):
        sorted_data = bubble_sort(test_data.copy())
    
    end_time = time.time()
    elapsed_time = end_time - start_time
    
    print(f"Total time: {elapsed_time:.2f} seconds")
    print(f"Average per iteration: {elapsed_time / iterations:.4f} seconds")
    print("Benchmark completed successfully!")

if __name__ == "__main__":
    main()
