id = int(input("Nhập mã bệnh nhân gồm 3 số: "))
id_patiend = f"BN{id}"
temperature = float(input("Nhiệt độ cơ thể: "))
heart_rate = int(input("Nhịp tim: "))

print("--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---")
print("Mã bệnh nhân: ",id_patiend)
print("Nhiệt độ cơ thể: ",temperature , "độ C")
print("=> Kiểu dữ liệu hệ thống ghi nhận: ", type(temperature))
print("Nhịp tim: ", heart_rate , "nhịp/phút")
print("=> Kiểu dữ liệu hệ thống ghi nhận: ", type(heart_rate))
print("----------------------")
print("Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!")