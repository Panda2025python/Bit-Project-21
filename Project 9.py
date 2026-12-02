def find_last_occurrence(arr, target):
    last_index = -1
    for i in range(len(arr)):
        if arr[i] == target:
            last_index = i
    return last_index

array = [1, 2, 3, 4, 1, 5, 1, 4]
target_element = 1

result = find_last_occurrence(array, target_element)
print(f"Last occurrence of the element {target_element} is index {result}")
