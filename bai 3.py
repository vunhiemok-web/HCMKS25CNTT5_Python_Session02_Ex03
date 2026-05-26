# Dữ liệu đầu vào: Họ và tên bệnh nhân, Tuổi của bệnh nhân
# Định dạng đầu ra: Tên(chuỗi), Tuổi(số nguyên) và Kết quả phân luồng(chuỗi)

# Dùng if-elif-else để xếp loại ưu tiên(<6 hoặc >= 80) hoặc binh thường (6 - 79)

# Nhập dữ liệu - kiểm tra độ tuổi nếu 
# tuổi bé hơn 0 -> Nhập lại
# tuổi >= 80 -> ưu tiên
# tuổi >= 6 và < 80 -> Bình thường
# tuổi < 6 -> ưu tiên
# => In phiếu

name_patient = input("Nhập họ và tên bệnh nhân: ")
age_patient = int(input("Nhập tuổi bệnh nhân: "))

if name_patient.strip() == "" or age_patient < 0 or age_patient > 150:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")

else:

    if age_patient < 6:
        result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."

    elif age_patient >= 80:
        result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."

    else:
        result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

    print("\n===== PHIẾU KHÁM BỆNH ĐIỆN TỬ =====")

    print(f"Họ và tên: {name_patient}")
    print(f"Tuổi: {age_patient}")
    print(f"Kết quả phân luồng: {result}")