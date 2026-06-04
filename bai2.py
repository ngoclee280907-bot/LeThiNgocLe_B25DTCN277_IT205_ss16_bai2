# PHÂN TÍCH LỖI
# câu 1: new_prescription = old_prescription tạo thêm tham chiếu,
# 2 biến cùng trỏ đến 1 list nên sửa cái này sẽ ảnh hưởng cái kia
# câu 2: copy bằng old_prescription.copy() hoặc old_prescription[:]
# câu 3: replace() tạo chuỗi mới nhưng không gán lại nên không đổi dữ liệu
# câu 4: gán lại new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")

# SỬA LỖI   
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

def update_prescription(old_prescription):
    new_prescription = old_prescription.copy()
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    new_prescription.append("Oresol")
    return new_prescription

today_prescription = update_prescription(yesterday_prescription)
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)
