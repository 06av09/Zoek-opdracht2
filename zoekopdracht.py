import time
import random


def linear_search(arr, target):
    """
    Lineaire zoekalgoritme. Zoekt de target sequentieel in de array.
    """
    for element in arr:
        if element == target:
            return True  # Target gevonden
    return False # Target niet gevonden


def binary_search(arr, target):
    """
    Binaire zoekalgoritme. Zoekt de target in een gesorteerde array.
    (Iteratieve implementatie)
    """
    low = 0
    high = len(arr) - 1

    while low <= high:
   
        mid = (low + high) // 2 

 
        if arr[mid] == target:
            return True  # Target gevonden
        elif arr[mid] < target:
       
            low = mid + 1
        else:
          
            high = mid - 1
            
    return False # Target niet gevonden



ARRAY_SIZE = 10000


sorted_array = sorted(random.sample(range(1, 20000), ARRAY_SIZE))

worst_case_target = 20001 

print(f"Testen met een gesorteerde array van {ARRAY_SIZE} elementen.")
print(f"Worst-case target (niet in array): {worst_case_target}\n")



start_time_linear = time.perf_counter()
linear_result = linear_search(sorted_array, worst_case_target)
end_time_linear = time.perf_counter()
runtime_linear = (end_time_linear - start_time_linear) * 1000 # In milliseconden



start_time_binary = time.perf_counter()
binary_result = binary_search(sorted_array, worst_case_target)
end_time_binary = time.perf_counter()
runtime_binary = (end_time_binary - start_time_binary) * 1000 # In milliseconden


#Resultaten
print("### 📉 Lineair Zoeken (O(n)) Resultaat ###")
print(f"Gevonden: {linear_result}")
print(f"Runtime: **{runtime_linear:.6f} milliseconden**")
print("*(De runtime is hoger omdat de hele array doorlopen moet worden.)*")

print("\n-------------------------------\n")

print("### 🚀 Binair Zoeken (O(log n)) Resultaat ###")
print(f"Gevonden: {binary_result}")
print(f"Runtime: **{runtime_binary:.6f} milliseconden**")
print("*(De runtime is veel lager omdat slechts een paar vergelijkingen nodig zijn.)*")