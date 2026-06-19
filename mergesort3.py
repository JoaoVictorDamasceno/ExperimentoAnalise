from mergesort2 import _merge

def mergesort3(arr):
    if len(arr) <= 1:
        return arr
    if len(arr) == 2:
        return arr if arr[0] <= arr[1] else [arr[1], arr[0]]
    third = len(arr) // 3
    left  = mergesort3(arr[:third])
    mid   = mergesort3(arr[third:2*third])
    right = mergesort3(arr[2*third:])
    return _merge3(left, mid, right)


def _merge3(a, b, c):
    result = []
    i = j = k = 0
    while i < len(a) and j < len(b) and k < len(c):
        if a[i] <= b[j] and a[i] <= c[k]:
            result.append(a[i]); i += 1
        elif b[j] <= a[i] and b[j] <= c[k]:
            result.append(b[j]); j += 1
        else:
            result.append(c[k]); k += 1
    temp = _merge(a[i:], b[j:])
    temp = _merge(temp, c[k:])
    result.extend(temp)
    return result