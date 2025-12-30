import threading
import time

# Function to print odd numbers
def print_odd():
    for i in range(1, 21):
        if i % 2 != 0:
            print(f"Odd: {i}")
            time.sleep(0.1)

# Function to print even numbers
def print_even():
    for i in range(1, 21):
        if i % 2 == 0:
            print(f"Even: {i}")
            time.sleep(0.1)

# Function to print multiples of 5
def print_multiples_of_5():
    for i in range(1, 21):
        if i % 5 == 0:
            print(f"Multiple of 5: {i}")
            time.sleep(0.1)

# Create threads
t1 = threading.Thread(target=print_odd)
t2 = threading.Thread(target=print_even)
t3 = threading.Thread(target=print_multiples_of_5)

# Start threads (run in parallel)
t1.start()
t2.start()
t3.start()

# Wait for all threads to finish
t1.join()
t2.join()
t3.join()

print("✅ All threads completed.")
