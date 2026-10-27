# -*- coding: utf-8 -*-
"""
BÀI TẬP 1: MÔ PHỎNG KẾ HOẠCH TÍCH LŨY HƯU TRÍ TỰ ĐỘNG
Luồng xử lý:
  1. Khởi tạo các tham số đầu vào (tuổi, số dư, tiền gửi, lãi suất, mục tiêu).
  2. Lặp theo từng năm bằng while cho đến khi số dư >= mục tiêu.
  3. Mỗi năm: tính lãi trên số dư đầu kỳ -> cộng tiền gửi mới -> in dòng báo cáo
     -> tăng tiền gửi năm sau 8% -> tăng tuổi và biến đếm năm.
  4. In kết luận số năm tích lũy và độ tuổi đạt mục tiêu.
"""


def dinh_dang_tien(so_tien: float) -> str:
    """Định dạng số tiền: dấu phẩy ngăn cách hàng nghìn, làm tròn đến đồng."""
    return f"{so_tien:,.0f} VNĐ"


def main():
    # ---------- 1. KHỞI TẠO THAM SỐ ----------
    tuoi = 25                    # Tuổi bắt đầu tích lũy
    so_du = 0.0                  # Số dư tài sản (tích lũy qua các năm)
    tien_gui = 60_000_000.0      # Tiền gửi năm đầu (5 triệu/tháng x 12)
    lai_suat = 0.10              # Lợi nhuận đầu tư bình quân 10%/năm
    tang_tien_gui = 0.08         # Khoản gửi tăng 8%/năm
    muc_tieu = 10_000_000_000.0  # Mục tiêu 10 tỷ VNĐ
    nam = 0                      # Biến đếm số năm tích lũy
    tuoi_bat_dau = tuoi

    # ---------- 2. IN TIÊU ĐỀ BẢNG ----------
    print("=== BÁO CÁO MÔ PHỎNG KẾ HOẠCH HƯU TRÍ TỰ ĐỘNG ===")
    print(f"Mục tiêu tài sản: {dinh_dang_tien(muc_tieu)}")
    print(f"{'Năm':>3} | {'Tuổi':>4} | {'Tiền gửi mới':>20} | "
          f"{'Tiền lãi phát sinh':>22} | {'Tài sản cuối năm':>24}")
    print("-" * 85)

    # ---------- 3. VÒNG LẶP CHÍNH ----------
    # Điều kiện dừng: so_du >= muc_tieu (kiểm tra trước mỗi lần lặp,
    # nên năm đạt mục tiêu vẫn được tính và in đầy đủ ở lần lặp trước đó).
    while so_du < muc_tieu:
        nam += 1                           # Tăng biến đếm năm

        tien_lai = so_du * lai_suat        # Lãi = số dư đầu kỳ x 10% (năm 1 = 0)
        so_du = so_du + tien_lai + tien_gui  # Số dư cuối năm

        # In dòng báo cáo của năm hiện tại (tuổi hiện tại chưa tăng)
        print(f"{nam:>3} | {tuoi:>4} | {dinh_dang_tien(tien_gui):>20} | "
              f"{dinh_dang_tien(tien_lai):>22} | {dinh_dang_tien(so_du):>24}")

        # Chuẩn bị cho năm kế tiếp
        tien_gui *= (1 + tang_tien_gui)    # Tiền gửi năm sau tăng 8%
        tuoi += 1                          # Tăng tuổi

    # ---------- 4. KẾT LUẬN ----------
    # Sau vòng lặp, 'tuoi' đã tăng thêm 1 so với năm đạt mục tiêu,
    # nên tuổi đạt mục tiêu thực tế = tuoi - 1 (= tuoi_bat_dau + nam - 1).
    tuoi_dat_muc_tieu = tuoi - 1
    print("-" * 85)
    print(f"KẾT LUẬN: Khách hàng sẽ đạt mục tiêu nghỉ hưu sau {nam} năm "
          f"(lúc {tuoi_dat_muc_tieu} tuổi).")
    print(f"Tài sản đạt được: {dinh_dang_tien(so_du)}")


if __name__ == "__main__":
    main()
