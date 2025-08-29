def merge_sort(items, key):
    if len(items) <= 1:
        return items[:]
    middle = len(items) // 2
    left = items[:middle]
    right = items[middle:]

    left_sorted = merge_sort(left, key)
    right_sorted = merge_sort(right, key)

    return merge(left_sorted, right_sorted, key)

def merge(left, right, key):
    l_idx = 0
    r_idx = 0
    result = []
    while l_idx < len(left) and r_idx < len(right):
        if key(left[l_idx]) <= key(right[r_idx]):
            result.append(left[l_idx])
            l_idx += 1
        else:
            result.append(right[r_idx])
            r_idx += 1

    while l_idx < len(left):
            result.append(left[l_idx])
            l_idx += 1

    while r_idx < len(right):
            result.append(right[r_idx])
            r_idx += 1

    return result
