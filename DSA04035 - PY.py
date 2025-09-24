MOD = 10**9 + 7

def pow_mod(a: int, b: int) -> int:
    if b == 0:
        return 1
    x = pow_mod(a, b // 2)
    x = (x * x) % MOD
    if b % 2 == 1:
        x = (x * a) % MOD
    return x

while True:
    a, b = map(int, input().split())
    if a == 0 and b == 0:
        break
    print(pow_mod(a % MOD, b))
