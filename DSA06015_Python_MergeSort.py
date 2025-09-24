def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        L, R = arr[:mid], arr[mid:]
        merge_sort(L)
        merge_sort(R)

        i = j = k = 0
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i];
                i += 1
            else:
                arr[k] = R[j];
                j += 1
            k += 1

        arr[k:] = L[i:] or R[j:]
    return arr
t = int(input())
while t > 0:
    N = int(input())
    A = list(map(int, input().split()))
    ans = merge_sort(A)
    print(" ".join(map(str, ans)))
    t -= 1