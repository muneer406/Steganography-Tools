# Bogo Sort
import time
import random

def is_sorted(data):
    for i in range(len(data) - 1):
        if data[i] > data[i + 1]:
            return False
    return True

def bogo_sort(data):
    while not is_sorted(data):
        shuffle(data)
    return data

def shuffle(data):
    for i in range(len(data)):
        j = random.randint(0, len(data) - 1)
        data[i], data[j] = data[j], data[i]


num = int(input("Enter the number of elements: "))
data = [random.randint(0, 100) for _ in range(num)]
print("Unsorted:", data)
s = time.time()
sorted_data = bogo_sort(data)
e = time.time()
print("Sorted:", sorted_data)

print("Time taken:", e-s)