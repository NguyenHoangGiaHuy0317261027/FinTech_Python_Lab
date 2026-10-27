# -*- coding: utf-8 -*-
"""
BÀI TẬP 3: MA TRẬN MÔ PHỎNG RỦI RO DANH MỤC (STRESS TESTING MATRIX)
Mô hình: V_moi = V_goc x (1 + 1.5 x dEx - 2.0 x dIr)

Luồng xử lý:
  1. Khai báo vốn gốc, hệ số nhạy cảm và hai danh sách kịch bản (tỷ giá, lãi suất).
  2. In tiêu đề bảng: mỗi kịch bản tỷ giá là một CỘT.
  3. Vòng lặp NGOÀI duyệt từng kịch bản lãi suất  -> mỗi lượt tạo một DÒNG.
     Vòng lặp TRONG duyệt từng kịch bản tỷ giá   -> mỗi lượt tính một Ô của dòng.
  4. Sau vòng lặp trong, xuống dòng; kết thúc khi duyệt hết cả hai danh sách
     (4 dòng x 3 cột = 12 phép tính).
"""


def main():
    # ---------- 1. KHỞI TẠO THAM SỐ ----------
    v_goc = 20.0                       # Giá trị danh mục ban đầu (Tỷ VNĐ)
    he_so_ty_gia = 1.5                 # Tỷ giá +1% -> danh mục +1.5%
    he_so_lai_suat = 2.0               # Lãi suất +1% -> danh mục -2.0%
    kich_ban_ty_gia = [-0.03, 0.0, 0.03]            # 3 kịch bản (cột)
    kich_ban_lai_suat = [-0.02, -0.01, 0.01, 0.02]  # 4 kịch bản (dòng)

    # ---------- 2. IN TIÊU ĐỀ ----------
    print("=== MA TRẬN PHÂN TÍCH ĐỘ NHẠY GIÁ TRỊ DANH MỤC (TỶ VNĐ) ===")
    print(f"Vốn danh mục ban đầu: {v_goc:.2f} Tỷ VNĐ")
    print()
    tieu_de_cot = " | ".join(f"{dex:+.1%}".rjust(9) for dex in kich_ban_ty_gia)
    print(f"{'Thay đổi Lãi suất (Dòng) \\ Tỷ giá (Cột)':<40} | {tieu_de_cot}")
    print("-" * 74)

    # ---------- 3. VÒNG LẶP LỒNG NHAU ----------
    so_phep_tinh = 0                   # Biến đếm số ô đã tính (kiểm tra = 12)
    for d_ir in kich_ban_lai_suat:     # Vòng NGOÀI: mỗi lượt = 1 dòng
        dong = f"{'Lãi suất: ' + format(d_ir, '+.1%'):<40}"
        for d_ex in kich_ban_ty_gia:   # Vòng TRONG: mỗi lượt = 1 ô trong dòng
            v_moi = v_goc * (1 + he_so_ty_gia * d_ex - he_so_lai_suat * d_ir)
            dong += f" | {v_moi:>5.2f} Tỷ"
            so_phep_tinh += 1
        print(dong)                    # In xong 1 dòng sau khi vòng trong kết thúc

    print("-" * 74)
    print(f"Tổng số kịch bản đã mô phỏng: {so_phep_tinh} "
          f"({len(kich_ban_lai_suat)} dòng x {len(kich_ban_ty_gia)} cột)")


if __name__ == "__main__":
    main()
