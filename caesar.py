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

# Hàm mã hóa/giải mã Caesar
def caesar(s, k):
    result = ""
    for c in s:
        if c in abc:
            old_index = abc.find(c)
            new_index = (old_index + k) % len(abc)
            result += abc[new_index]
        else:
            result += c  # Giữ nguyên ký tự không có trong bảng
    return result



def main():
    message = input("Nhập chuỗi cần mã hóa/giải mã: ")
    while True:
        try:
            key = int(input("Nhập key (số bước dịch, âm để giải mã): "))
            break
        except ValueError:
            print(" Vui lòng nhập số nguyên!")

    encrypted = caesar(message, key)
    decrypted = caesar(encrypted, -key)

    print("\n Mã hóa: ", encrypted)
    print(" Giải mã: ", decrypted)

if __name__ == "__main__":
    main()