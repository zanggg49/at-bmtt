import random
from sympy import isprime

# Hàm tính Ước chung lớn nhất
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

# Hàm tính nghịch đảo modular (mô-đun)
def mod_inverse(a, m):
    m0, x0, x1 = m, 0, 1
    if m == 1:
        return 0
    while a > 1:
        q = a // m
        m, a = a % m, m
        x0, x1 = x1 - q * x0, x0
    if x1 < 0:
        x1 += m0
    return x1

# Hàm sinh cặp khóa ElGamal
def generate_elgamal_keys():
    while True:
        try:
            p = int(input("Nhập số nguyên tố p: "))
            if isprime(p):  #kiểm tra số nguyên tố
                break
            else:
                print("p phải là số nguyên tố!")
        except ValueError:
            print(" Vui lòng nhập số nguyên hợp lệ!")
            
    a = random.randint(2, p-1)  # Chọn số ngẫu nhiên làm số sinh g

    x = random.randint(2, p-2)  # Khóa riêng x
    y = pow(a, x, p)  # Khóa công khai y = g^x mod p

    public_key = (p, a, y)
    private_key = x
    return public_key, private_key

# Hàm mã hóa ElGamal
def elgamal_encrypt(plain_text, public_key):
    p, a, y = public_key
    k = random.randint(2, p-2)  # Chọn số ngẫu nhiên k
    c1 = pow(a, k, p)
    c2 = (ord(plain_text) * pow(y, k, p)) % p  # Mã hóa ký tự
    return c1, c2

# Hàm giải mã ElGamal
def elgamal_decrypt(cipher_text, private_key, public_key):
    p, a, y = public_key
    c1, c2 = cipher_text
    x = private_key
    s = pow(c1, x, p)  # Tính s = c1^x mod p
    s_inv = mod_inverse(s, p)  # Tính nghịch đảo của s
    m = (c2 * s_inv) % p  # Giải mã ký tự
    return chr(m)

public_key, private_key = generate_elgamal_keys()

message = input("Nhập bản rõ cần mã hóa: ")

cipher_text = [elgamal_encrypt(char, public_key) for char in message]
print("\nBản mã hóa:", cipher_text)

decrypted_message = ''.join([elgamal_decrypt(c, private_key, public_key) for c in cipher_text])
print("\nBản giải mã:", decrypted_message)