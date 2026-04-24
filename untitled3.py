import math

# FunSimple28: Tublikni tekshirish
def IsPrime(N):
    if N < 2: return False
    for i in range(2, int(N**0.5) + 1):
        if N % i == 0: return False
    return True

# FunSimple29: Raqamlar soni
def DigitCount(K):
    return len(str(abs(K)))

# FunSimple30: N-chi raqamni topish
def DigitN(K, N):
    s = str(abs(K))
    if len(s) < N: return -1
    return int(s[N-1])

# FunSimple31: Palindromlikni tekshirish
def IsPalindrom(N):
    s = str(abs(N))
    return s == s[::-1]

# FunSimple32: Gradusdan radianga
def DegToRad(D):
    return D * math.pi / 180

# FunSimple33: Radiandan gradusga
def RadToDeg(R):
    return R * 180 / math.pi

# FunSimple34: Faktorial N!
def Fact(N):
    f = 1
    for i in range(1, N + 1):
        f *= i
    return f

# FunSimple35: Ikkilangan faktorial N!!
def Fact2(N):
    f = 1
    for i in range(N, 0, -2):
        f *= i
    return f

# FunSimple36: Fibonachchi soni
def Fib(N):
    if N <= 0: return 0
    a, b = 0, 1
    for _ in range(2, N + 1):
        a, b = b, a + b
    return b

# FunSimple37: Power1 (A^B)
def Power1(A, B):
    return A ** B

# FunSimple38: Power2 (Butun daraja)
def Power2(A, N):
    if N == 0: return 1.0
    res = 1.0
    for _ in range(abs(N)):
        res *= A
    return res if N > 0 else 1 / res

# FunSimple39: Power3 (Umumiy daraja)
def Power3(A, N):
    if N % 1 == 0: # Agar daraja butun bo'lsa
        return Power2(A, int(N))
    else:
        return Power1(A, N)

# FunSimple40: Exp(x, eps) yig'indisi
def Exp1(x, eps):
    yigindi = 1.0
    had = 1.0
    n = 1
    while True:
        had *= x / n
        if abs(had) < eps: break
        yigindi += had
        n += 1
    return yigindi

# FunSimple41: sin(x, eps) yig'indisi
def Sin1(x, eps):
    yigindi = x
    had = x
    n = 1
    while True:
        had *= -x * x / ((2*n) * (2*n + 1))
        if abs(had) < eps: break
        yigindi += had
        n += 1
    return yigindi

# FunSimple42: cos(x, eps) yig'indisi
def Cos1(x, eps):
    yigindi = 1.0
    had = 1.0
    n = 1
    while True:
        had *= -x * x / ((2*n - 1) * (2*n))
        if abs(had) < eps: break
        yigindi += had
        n += 1
    return yigindi

# --- ASOSIY QISM (Test qilish uchun) ---
print("--- MASALALARNI TEKSHIRISH ---")

# Masalan, 31-masala: 5 ta sondan nechtasi palindrom
count_p = 0
print("\n31-masala uchun 5 ta son kiriting:")
for i in range(5):
    val = int(input(f"{i+1}-son: "))
    if IsPalindrom(val): count_p += 1
print(f"Palindromlar soni: {count_p}")

# Masalan, 34-masala: 3 ta son faktoriali
print("\n34-masala (Faktorial):")
for n in [5, 6, 7]:
    print(f"{n}! = {Fact(n)}")

# Masalan, 41-masala: Sin(x, eps)
x_val = 1.5
eps_val = 0.0001
print(f"\n41-masala: Sin({x_val}) taqriban = {Sin1(x_val, eps_val)}")