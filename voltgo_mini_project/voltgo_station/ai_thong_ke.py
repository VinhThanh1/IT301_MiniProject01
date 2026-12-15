"""Phần 2 (AI-2): các hàm AI cần được đánh giá trong NHAT_KY_AI.md."""


def ai_tong_kwh(ds_phien):
    """Tổng kWh của mọi phiên."""
    tong = 0
    for phien in ds_phien:
        tong += phien["kwh"]
    return tong


def ai_bo_phien_xong(ds_phien):
    """Bản AI ban đầu: có lỗi sửa trực tiếp danh sách trong khi duyệt."""
    for phien in ds_phien:
        if phien["trang_thai"] == "xong":
            ds_phien.remove(phien)
    return ds_phien


def ai_dem_luot(ds_bien_so):
    """Đếm số lượt theo thứ tự xuất hiện đầu tiên."""
    ket_qua = []
    for bs in ds_bien_so:
        if bs not in [cap[0] for cap in ket_qua]:
            ket_qua.append((bs, ds_bien_so.count(bs)))
    return ket_qua


def bo_phien_xong(ds_phien):
    """Trả list mới gồm các phiên chưa xong, giữ thứ tự, không sửa đầu vào; O(n)."""
    ket_qua = []
    for phien in ds_phien:
        if phien["trang_thai"] != "xong":
            ket_qua.append(phien)
    return ket_qua
