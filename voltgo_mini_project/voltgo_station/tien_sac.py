"""Phần 2 (AI-1): tính tiền sạc theo bậc, bằng đệ quy."""

BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tính tiền theo bảng giá bậc thang bằng đệ quy."""
    if isinstance(kwh, bool) or not isinstance(kwh, int) or kwh < 0:
        raise ValueError("Số kWh phải là số nguyên không âm")
    if not isinstance(bang_gia, (list, tuple)) or len(bang_gia) == 0:
        raise ValueError("Bảng giá không hợp lệ")

    def tinh(so_con_lai, bac):
        if so_con_lai == 0:
            return 0
        if bac >= len(bang_gia):
            raise ValueError("Bảng giá không có bậc cuối không giới hạn")
        gioi_han, don_gia = bang_gia[bac]
        if gioi_han is None:
            return so_con_lai * don_gia
        if not isinstance(gioi_han, int) or gioi_han <= 0:
            raise ValueError("Bảng giá không hợp lệ")
        dung = min(so_con_lai, gioi_han)
        return dung * don_gia + tinh(so_con_lai - dung, bac + 1)

    return tinh(kwh, 0)


def dinh_dang_tien(so_tien):
    """Có sẵn. 137500 -> '137.500đ'."""
    return f"{so_tien:,}".replace(",", ".") + "đ"
