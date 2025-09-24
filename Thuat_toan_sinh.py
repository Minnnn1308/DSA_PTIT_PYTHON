import itertools

# Tổ hợp (combinations)
for combo in itertools.combinations([1,2,3,4], 2):
    print(combo)  # (1,2), (1,3), (1,4), (2,3), (2,4), (3,4)

# Chỉnh hợp (permutations)
for perm in itertools.permutations([1,2,3], 2):
    print(perm)  # (1,2), (1,3), (2,1), (2,3), (3,1), (3,2)

# Tích Descartes (product)
for prod in itertools.product([1,2], ['a','b']):
    print(prod)  # (1,'a'), (1,'b'), (2,'a'), (2,'b')

# Tổ hợp lặp (combinations with replacement)
for combo in itertools.combinations_with_replacement([1,2,3], 2):
    print(combo)  # (1,1), (1,2), (1,3), (2,2), (2,3), (3,3)

# Sinh tất cả dãy nhị phân độ dài n
n = 3
for i in range(2**n):
    binary = bin(i)[2:].zfill(n)
    print(binary)  # 000, 001, 010, 011, 100, 101, 110, 111

# Sinh hoán vị bằng đệ quy
def generate_permutations(arr, start=0):
    if start == len(arr) - 1:
        print(arr)
    else:
        for i in range(start, len(arr)):
            arr[start], arr[i] = arr[i], arr[start]
            generate_permutations(arr, start + 1)
            arr[start], arr[i] = arr[i], arr[start]

generate_permutations([1,2,3])

# Sinh tổ hợp chập k của n
def to_hop(arr, k, bd=0, lst=[]):
    if len(lst) == k:
        print(lst)
        return
    for i in range(bd, len(arr)):
        to_hop(arr, k, i + 1, lst + [arr[i]])

to_hop([1,2,3,4], 2)

# Sinh số nguyên liên tiếp
numbers = list(range(1, 6))  # [1, 2, 3, 4, 5]

# Sinh chuỗi ký tự
chars = [chr(ord('a') + i) for i in range(5)]  # ['a', 'b', 'c', 'd', 'e']

# Sinh số chẵn từ 0 đến 10
even_numbers = (x for x in range(11) if x % 2 == 0)
for num in even_numbers:
    print(num)
