n = int(input())
for i in range(2**n):
    s = bin(i)[2:].zfill(n)
if s == s[::-1]:
    print(s, " ")