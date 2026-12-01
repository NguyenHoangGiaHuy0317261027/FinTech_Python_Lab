# CHƯƠNG TRÌNH MÔ PHỎNG KẾ HOẠCH HƯU TRÍ


import math
import datetime
import random   

# 1. Nhập dữ liệu đầu vào 
so_von_ban_dau =float(input("Nhập số vốn ban đầu: "))
so_nam_nghi_huu = int(input("Nhập số năm nghỉ hưu: "))

# 2. Tính ngày hiện tại và ngày hưu trí
ngay_hien_tai = datetime.datetime.now() 
ngay_toi_han = ngay_hien_tai.replace(year=ngay_hien_tai.year + so_nam_nghi_huu)

# 3. Mô phỏng tài sản trong 10 năm nghỉ hưu
so_tai_san = []

for i in range(10):
    tai_san = so_von_ban_dau 
    for nam in range(so_nam_nghi_huu):
        lai_suat = random.uniform(-0.02, 0.12)  
        tai_san *= (1 + lai_suat)
    so_tai_san.append(tai_san)
#  Tính tài sản thấp nhất và cao nhất
tai_san_thap_nhat = min(so_tai_san)
tai_san_cao_nhat = max(so_tai_san)
# 4. In kết quả mô phỏng

print("\n---BIÊN LAI BÁO CÁO---")
print("Ngày lập kế hoạch: ", ngay_hien_tai.strftime("%d/%m/%Y %H:%M:%S"))
print("Ngày tới hạn: ", ngay_toi_han.strftime("%d/%m/%Y"))
print("Tài sản thấp nhất: ", f"{tai_san_thap_nhat:,.0f} VND")
print("Tài sản cao nhất: ", f"{tai_san_cao_nhat:,.0f} VND")




