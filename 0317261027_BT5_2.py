# -*- coding: utf-8 -*-
"""
BÀI TẬP 2: ĐỊNH GIÁ TRÁI PHIẾU DOANH NGHIỆP (COUPON BOND VALUATION)
Công thức: P0 = SUM_{t=1..N} C / (1+y)^t  +  F / (1+y)^N

Luồng xử lý:
  1. Khai báo thông số trái phiếu (F, c, N, y) và tính coupon hàng năm C = F x c.
  2. Vòng lặp for t in range(1, N + 1): chiết khấu coupon của từng năm về hiện tại,
     in ra từng dòng và cộng dồn vào tong_pv_coupon.
  3. Chiết khấu mệnh giá gốc nhận lại ở năm N.
  4. Cộng hai thành phần để ra giá lý thuyết P0, so sánh với mệnh giá F
     để kết luận Premium / Par / Discount.
"""


def dinh_dang_tien(so_tien: float) -> str:
    """Định dạng số tiền: ngăn cách hàng nghìn bằng dấu phẩy, làm tròn đến đồng."""
    return f"{so_tien:,.0f} VNĐ"


def main():
    # ---------- 1. KHỞI TẠO THAM SỐ ----------
    F = 1_000_000.0      # Mệnh giá trái phiếu
    c = 0.09             # Lãi suất coupon 9%/năm
    N = 10               # Thời hạn 10 năm
    y = 0.085            # Lợi suất kỳ vọng thị trường (YTM) 8.5%/năm

    C = F * c            # Tiền lãi coupon trả mỗi năm
    tong_pv_coupon = 0.0 # Biến tích lũy tổng PV của các khoản coupon

    print("=== BÁO CÁO ĐỊNH GIÁ TRÁI PHIẾU DOANH NGHIỆP ===")
    print(f"Mệnh giá (F): {dinh_dang_tien(F)} | Coupon: {c:.1%}/năm | "
          f"Kỳ hạn: {N} năm | YTM: {y:.1%}/năm")
    print(f"Tiền lãi coupon hàng năm (C = F x c): {dinh_dang_tien(C)}")
    print()
    print(f"{'Năm (t)':>7} | {'Dòng tiền coupon':>20} | {'Hệ số chiết khấu':>17} | "
          f"{'PV của coupon':>20}")
    print("-" * 75)

    # ---------- 2. VÒNG LẶP CHIẾT KHẤU COUPON ----------
    # t chạy từ 1 đến N (range dừng trước N + 1 nên t cuối cùng = N = 10)
    for t in range(1, N + 1):
        he_so = 1 / ((1 + y) ** t)      # Hệ số chiết khấu năm t
        pv_c = C / ((1 + y) ** t)       # PV của coupon năm t
        tong_pv_coupon += pv_c          # Cộng dồn vào tổng
        print(f"{t:>7} | {dinh_dang_tien(C):>20} | {he_so:>17.6f} | "
              f"{dinh_dang_tien(pv_c):>20}")

    print("-" * 75)
    print(f"{'Tổng PV coupon':>7} {'':>40} {dinh_dang_tien(tong_pv_coupon):>20}")
    print()

    # ---------- 3. PV CỦA MỆNH GIÁ GỐC (nhận lại cuối năm N) ----------
    pv_f = F / ((1 + y) ** N)

    # ---------- 4. GIÁ LÝ THUYẾT VÀ KẾT LUẬN ----------
    gia_trai_phieu = tong_pv_coupon + pv_f

    print(f"Tổng PV các khoản coupon (năm 1-{N}) : {dinh_dang_tien(tong_pv_coupon)}")
    print(f"PV mệnh giá gốc (năm {N})            : {dinh_dang_tien(pv_f)}")
    print(f"GIÁ LÝ THUYẾT TRÁI PHIẾU (P0)       : {dinh_dang_tien(gia_trai_phieu)}")
    print("-" * 75)

    # So sánh giá với mệnh giá (dùng round để tránh sai số số thực khi bằng nhau)
    if round(gia_trai_phieu, 2) > F:
        trang_thai = "CAO HƠN mệnh giá (Premium)"
    elif round(gia_trai_phieu, 2) < F:
        trang_thai = "THẤP HƠN mệnh giá (Discount)"
    else:
        trang_thai = "ĐÚNG mệnh giá (Par)"

    chenh_lech = gia_trai_phieu - F
    print(f"KẾT LUẬN: Trái phiếu đang được bán {trang_thai}.")
    print(f"Chênh lệch so với mệnh giá: {chenh_lech:+,.0f} VNĐ "
          f"(coupon {c:.1%} {'>' if c > y else '<' if c < y else '='} YTM {y:.1%}).")


if __name__ == "__main__":
    main()
