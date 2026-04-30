def sum_array(arr):
    total = 0
    for i in range(len(arr)):
        total += arr[i]
    return total
 
arr = [10, 20, 30, 40, 50]
print("1. Sum of array:", sum_array(arr))
 
 
def average_array(arr):
    total = 0
    count = 0
    for i in range(len(arr)):
        total += arr[i]
        count += 1
    return total / count if count != 0 else 0
 
arr = [10, 20, 30, 40, 50]
print("2. Average of array:", average_array(arr))
 
 
def find_index(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1  
 
arr = [10, 20, 30, 40, 50]
print("3. Index of 30:", find_index(arr, 30))
print("   Index of 99:", find_index(arr, 99))
 

def contains(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return True
    return False
 
arr = [10, 20, 30, 40, 50]
print("4. Contains 40?", contains(arr, 40))
print("   Contains 99?", contains(arr, 99))
 

def remove_element(arr, target):
    new_arr = []
    for i in range(len(arr)):
        if arr[i] != target:
            new_arr += [arr[i]]
    return new_arr
 
arr = [10, 20, 30, 40, 50]
print("5. After removing 30:", remove_element(arr, 30))
 

def copy_array(arr):
    new_arr = []
    for i in range(len(arr)):
        new_arr += [arr[i]]
    return new_arr
 
arr = [10, 20, 30, 40, 50]
copied = copy_array(arr)
print("6. Copied array:", copied)
 
 
def insert_at(arr, index, value):
    new_arr = []
    for i in range(len(arr)):
        if i == index:
            new_arr += [value]
        new_arr += [arr[i]]
    if index >= len(arr):   
        new_arr += [value]
    return new_arr
 
arr = [10, 20, 30, 40, 50]
print("7. After inserting 99 at index 2:", insert_at(arr, 2, 99))
 
 
def min_max(arr):
    minimum = arr[0]
    maximum = arr[0]
    for i in range(1, len(arr)):
        if arr[i] < minimum:
            minimum = arr[i]
        if arr[i] > maximum:
            maximum = arr[i]
    return minimum, maximum
 
arr = [40, 10, 50, 20, 30]
mn, mx = min_max(arr)
print("8. Minimum:", mn, "| Maximum:", mx)
 

def reverse_array(arr):
    new_arr = []
    for i in range(len(arr) - 1, -1, -1):
        new_arr += [arr[i]]
    return new_arr
 
arr = [10, 20, 30, 40, 50]
print("9. Reversed array:", reverse_array(arr))
 
 
def find_duplicates(arr):
    duplicates = []
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] == arr[j]:
                # Add to duplicates only if not already added
                found = False
                for k in range(len(duplicates)):
                    if duplicates[k] == arr[i]:
                        found = True
                        break
                if not found:
                    duplicates += [arr[i]]
    return duplicates
 
arr = [10, 20, 30, 10, 40, 20, 50]
print("10. Duplicate values:", find_duplicates(arr))
 

def common_elements(arr1, arr2):
    common = []
    for i in range(len(arr1)):
        for j in range(len(arr2)):
            if arr1[i] == arr2[j]:
                
                found = False
                for k in range(len(common)):
                    if common[k] == arr1[i]:
                        found = True
                        break
                if not found:
                    common += [arr1[i]]
    return common
 
arr1 = [10, 20, 30, 40, 50]
arr2 = [30, 40, 60, 70, 10]
print("11. Common elements:", common_elements(arr1, arr2))
 

def remove_duplicates(arr):
    unique = []
    for i in range(len(arr)):
        found = False
        for j in range(len(unique)):
            if unique[j] == arr[i]:
                found = True
                break
        if not found:
            unique += [arr[i]]
    return unique
 
arr = [10, 20, 30, 10, 40, 20, 50]
print("12. Array after removing duplicates:", remove_duplicates(arr))
 
 
def second_largest(arr):
    largest = arr[0]
    second = None
 
    for i in range(1, len(arr)):
        if arr[i] > largest:
            largest = arr[i]
 
   
    for i in range(len(arr)):
        if arr[i] != largest:
            if second is None or arr[i] > second:
                second = arr[i]
 
    return second
 
arr = [10, 50, 30, 20, 40]
print("13/14. Second largest number:", second_largest(arr))
 
 
def count_even_odd(arr):
    even_count = 0
    odd_count = 0
    for i in range(len(arr)):
        if arr[i] % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
    return even_count, odd_count
 
arr = [10, 15, 20, 25, 30, 35, 40]
evens, odds = count_even_odd(arr)
print("15. Even count:", evens, "| Odd count:", odds)
 
  
def largest_smallest_diff(arr):
    smallest = arr[0]
    largest = arr[0]
    for i in range(1, len(arr)):
        if arr[i] < smallest:
            smallest = arr[i]
        if arr[i] > largest:
            largest = arr[i]
    return largest - smallest
 
arr = [10, 50, 30, 20, 40]
print("16. Difference (max - min):", largest_smallest_diff(arr))
 
 

def contains_both(arr, val1, val2):
    found1 = False
    found2 = False
    for i in range(len(arr)):
        if arr[i] == val1:
            found1 = True
        if arr[i] == val2:
            found2 = True
    return found1 and found2
 
arr = [5, 12, 23, 45, 67]
print("17. Contains both 12 and 23?", contains_both(arr, 12, 23))
 
arr2 = [5, 12, 45, 67, 89]
print("    Contains both 12 and 23?", contains_both(arr2, 12, 23))
 
 
def remove_dup_new_array(arr):
    unique = []
    for i in range(len(arr)):
        is_duplicate = False
        for j in range(len(unique)):
            if unique[j] == arr[i]:
                is_duplicate = True
                break
        if not is_duplicate:
            unique += [arr[i]]
    return unique
 
arr = [1, 2, 3, 2, 4, 3, 5, 1, 6]
original = arr
new_arr = remove_dup_new_array(arr)
print("18. Original array :", original)
print("    New array (no duplicates):", new_arr)
 