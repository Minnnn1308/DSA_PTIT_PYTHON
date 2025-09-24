t = int(input().strip())
for _ in range(t):
    data = input().split()
    n = int(data[0])
    x = int(data[1])
    arr = list(map(int, input().split()))

    sorted_arr = sorted(arr, key=lambda a: abs(x - a))

    print(" ".join(map(str, sorted_arr)))