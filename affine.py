# Bảng chữ cái tiếng Việt có dấu (gồm chữ thường và in hoa)
abc = (
    "aăâbcdđeêghiklmnoôơpqrstuưvxy"
    "áàảãạắằẳẵặấầẩẫậéèẻẽẹếềểễệ"
    "íìỉĩịóòỏõọốồổỗộớờởỡợúùủũụ"
    "ứừửữựýỳỷỹỵ"
    "AĂÂBCDĐEÊGHIKLMNOÔƠPQRSTUƯVXY"
    "ÁÀẢÃẠẮẰẲẴẶẤẦẨẪẬÉÈẺẼẸẾỀỂỄỆ"
    "ÍÌỈĨỊÓÒỎÕỌỐỒỔỖỘỚỜỞỠỢÚÙỦŨỤ"
    "ỨỪỬỮỰÝỲỶỸỴ"
)
#thuật toán tìm ước chung lớn nhất gcd(a,b)
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a
        
   
# thuật toán oclit tìm nghịch đảo a^(-1) mod n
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
# Hàm mã hóa Affine
def affine_encrypt(s, a, b):
    m = len(abc)
    result = ""

    for c in s:
        if c in abc:
            x = abc.find(c)  # Vị trí của ký tự trong bảng chữ cái
            new_x = (a * x + b) % m  # Mã hóa ký tự theo công thức Affine
            result += abc[new_x]
        else:
            result += c  # Giữ nguyên ký tự không có trong bảng
    return result

# Hàm giải mã Affine
def affine_decrypt(s, a, b):
    m = len(abc)
    a_inv = mod_inverse(a, m)  # Tính nghịch đảo của a mod m
    if a_inv is None:
        return "Không thể giải mã, a không có nghịch đảo với m!"
    
    result = ""

    for c in s:
        if c in abc:
            x = abc.find(c)
            new_x = (a_inv * (x - b)) % m  # Giải mã ký tự theo công thức Affine
            result += abc[new_x]
        else:
            result += c  # Giữ nguyên ký tự không có trong bảng
    return result

def main():
    
    # Nhập thông tin
    message = input("Nhập chuỗi cần mã hóa/giải mã: ")
    
    while True:
        try:
            a = int(input("Nhập a (khóa mã hóa, a phải coprime với m): "))
            b = int(input("Nhập b (khóa dịch): "))
            break
        except ValueError:
            print(" Vui lòng nhập số nguyên!")

    # Mã hóa
    encrypted = affine_encrypt(message, a, b)
    # Giải mã
    decrypted = affine_decrypt(encrypted, a, b)

    # In kết quả
    print("\n Mã hóa: ", encrypted)
    print(" Giải mã: ", decrypted)