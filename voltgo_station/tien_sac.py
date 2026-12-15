"""Phần 2 (AI-1): tính tiền sạc theo bậc, bằng đệ quy."""

# Mỗi bậc: (số kWh của bậc, đơn giá đồng/kWh); bậc cuối không giới hạn (None).
BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tiền sạc kwh (số nguyên >= 0) theo bảng giá bậc thang, tính bằng đệ quy trên bang_gia.
    Không dùng for, while, comprehension, sum(), map(), reduce().
    Ví dụ: tien_sac(35) = 10*3500 + 20*4000 + 5*4500 = 137500; tien_sac(0) = 0."""
    # HOAN_THIEN
    def tinh_bac(kwh_con_lai, vi_tri):
        if kwh_con_lai == 0:
            return 0

        gioi_han, don_gia = bang_gia[vi_tri]
        if gioi_han is None:
            return kwh_con_lai * don_gia

        so_kwh_bac_nay = min(kwh_con_lai, gioi_han)
        tien_bac_nay = so_kwh_bac_nay * don_gia
        return tien_bac_nay + tinh_bac(kwh_con_lai - so_kwh_bac_nay, vi_tri + 1)

    return tinh_bac(kwh, 0)


def dinh_dang_tien(so_tien):
    """Có sẵn. 137500 -> "137.500đ"."""
    return f"{so_tien:,}".replace(",", ".") + "đ"
