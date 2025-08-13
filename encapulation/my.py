
#Unique Elements Function
def unique_elements(lst):
    unique_list = []
    for item in lst:
        if item not in unique_list:  # check if already added
            unique_list.append(item)
    return unique_list

# Example usage:
data = [1, 2, 2, 3, 4, 1, 5]
print(unique_elements(data))



#List Rotation
def rotate_list(lst, k):
    if not lst:
        return []
    k = k % len(lst)  # handle if k > length of list
    return lst[-k:] + lst[:-k]

# Example usage:
data = [1, 2, 3, 4, 5]
print(rotate_list(data, 2))
