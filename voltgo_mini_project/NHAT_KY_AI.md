# NHAT_KY_AI – VoltGo Station

## Phạm vi sử dụng AI

AI được dùng để hỗ trợ phần AI-1 và AI-2 theo SRS. Không dùng phần mã do AI tạo cho nhóm AI-0 (`ctdl.py`, `lich_sac.py`, `test_cua_toi.py`); sinh viên tự viết, tự kiểm tra và phải giải thích được.

## Phản biện ba hàm `ai_*`

| Hàm | Đánh giá | Lý do và dữ liệu thử |
|---|---|---|
| `ai_tong_kwh` | Giữ, có thể bổ sung kiểm tra dữ liệu đầu vào nếu yêu cầu mở rộng | Với `[{"kwh": 2}, {"kwh": 3}]` trả 5. Hàm hiện tại đáp ứng đúng yêu cầu tổng kWh khi dữ liệu có khóa `kwh` hợp lệ. |
| `ai_bo_phien_xong` | Loại bỏ bản gốc, thay bằng `bo_phien_xong` | Bản gốc xóa phần tử ngay khi duyệt list, có thể bỏ sót phần tử "xong" đứng liền nhau và làm thay đổi danh sách đầu vào. |
| `ai_dem_luot` | Sửa nếu dữ liệu lớn; giữ được với dữ liệu nhỏ | Kết quả giữ thứ tự xuất hiện đầu tiên nhưng dùng `count` và dựng list tra cứu lặp lại, có thể đạt O(n²). Ràng buộc C-03 không cho dùng dict/set để tra cứu nhanh nên cần cân nhắc giải pháp không dùng hai cấu trúc này. |

## Dữ liệu phản biện `ai_bo_phien_xong`

```python
ds = [
    {"bien_so": "A", "kwh": 1, "trang_thai": "xong"},
    {"bien_so": "B", "kwh": 2, "trang_thai": "xong"},
    {"bien_so": "C", "kwh": 3, "trang_thai": "dang_sac"},
]
```

Bản AI gốc có thể bỏ sót phần tử `B` do xóa phần tử trong lúc duyệt, đồng thời trả lại chính list đầu vào. Bản `bo_phien_xong` tạo list mới, giữ `C`, và không thay đổi `ds`.

## Nhật ký kiểm chứng cần hoàn tất

Sinh viên cần chạy `python -m pytest -q` và ghi ngày chạy, môi trường Python, kết quả test thực tế; bổ sung ít nhất một trường hợp AI viết sai đã tự tái hiện và kiểm tra.
