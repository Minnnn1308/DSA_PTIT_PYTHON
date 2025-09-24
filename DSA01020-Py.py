def previous_binary(s):
    if all(ch == '0' for ch in s):
        return '1' * len(s)

    s = list(s)
    i = len(s) - 1
    while i >= 0 and s[i] == '0':
        s[i] = '1'
        i -= 1
    s[i] = '0'
    return ''.join(s)

t = int(input().strip())
for _ in range(t):
    x = input().strip()
    print(previous_binary(x))
