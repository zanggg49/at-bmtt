# Bảng chữ cái tiếng Việt đầy đủ
abc = (
    " aăâbcdđeêghiklmnoôơpqrstuưvxy"
    "áàảãạắằẳẵặấầẩẫậéèẻẽẹếềểễệ"
    "íìỉĩịóòỏõọốồổỗộớờởỡợúùủũụ"
    "ứừửữựýỳỷỹỵ"
    "AĂÂBCDĐEÊGHIKLMNOÔƠPQRSTUƯVXY"
    "ÁÀẢÃẠẮẰẲẴẶẤẦẨẪẬÉÈẺẼẸẾỀỂỄỆ"
    "ÍÌỈĨỊÓÒỎÕỌỐỒỔỖỘỚỜỞỠỢÚÙỦŨỤ"
    "ỨỪỬỮỰÝỲỶỸỴ"
)

# Lũy thừa modulo
def luy_thua(a, b, n):
    f= 1
    a = a % n  # Cập nhật a nếu a >= n
    
    while b > 0:
        # Nếu b lẻ, nhân res với a
        if b % 2 == 1:
            f = (f* a) % n
        
        # b phải là số chẵn ngay sau đó, thực hiện bình phương a
        a = (a * a) % n
        b //= 2  # Dịch phải nhị phân (tương đương b >> 1)
        
    return f

# Nghịch đảo modulo
def nghich_dao_mod(e, phi_n):
    for d in range(2, phi_n):
        if (e * d) % phi_n == 1:
            return d
    return -1

# Ước chung lớn nhất
def ucln(a, b):
    while b != 0:
        a, b = b, a % b
    return a

# Sinh khóa RSA
def tao_khoa():
    p = 7919
    q = 1009
    n = p * q
    phi_n = (p - 1) * (q - 1)

    # Chọn e sao cho gcd(e, phi_n) = 1
    for e in range(2, phi_n):
        if ucln(e, phi_n) == 1:
            break

    d = nghich_dao_mod(e, phi_n)
    return e, d, n

# Chuyển đổi chữ -> list số
def chuyendoi1(s, abc):
    ma = []
    for c in s:
        if c in abc:
            idx = abc.find(c)
            ma.append(idx)
    return ma

# Chuyển đổi list số -> chữ
def chuyendoi2(lst, abc):
    text = ""
    for num in lst:
        text += abc[num]
    return text

# Mã hóa 1 số
def ma_hoa(m, e, n):
    return luy_thua(m, e, n)

# Giải mã 1 số
def giai_ma(c, d, n):
    return luy_thua(c, d, n)

# Chương trình chính
if __name__ == "__main__":
    # Tạo khóa
    e, d, n = tao_khoa()
    s = input("Nhập vào thông điệp: ")
    print(f"Khóa công khai (e, n): ({e}, {n})")
    print(f"Khóa bí mật (d, n): ({d}, {n})")

    # Chuyển thông điệp thành list số
    m = chuyendoi1(s, abc)

    # Mã hóa từng số
    C = [ma_hoa(x, e, n) for x in m]
    print("Bản mã:", C)

    # Giải mã từng số
    ban_ro = [giai_ma(x, d, n) for x in C]

    # Chuyển về chữ
    h = chuyendoi2(ban_ro, abc)
    print("Bản rõ sau giải mã:", h)