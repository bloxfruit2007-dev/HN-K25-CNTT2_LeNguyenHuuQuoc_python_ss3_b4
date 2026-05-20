total_new_employee = 0 
while total_new_employee <= 0 :
    total_new_employee = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này:"))
    if total_new_employee <= 0:
        print("[LỖI]Số lượng không hợp lệ! vui lòng nhập một con số lớn hơn 0")
print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {total_new_employee} nhân sự mới:")
print ("---CHƯƠNG TRÌNH KẾT THÚC---")