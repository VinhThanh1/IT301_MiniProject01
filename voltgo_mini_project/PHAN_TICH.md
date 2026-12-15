# PHAN_TICH – VoltGo Station

## 1. Cấu trúc dữ liệu và lựa chọn

| Chức năng | Cấu trúc | Độ phức tạp | Lý do / phương án loại |
|---|---|---|---|
| Hàng chờ ưu tiên, thường | LinkedQueue | enqueue/dequeue O(1), tìm xe O(n) | FIFO; không dùng list/deque làm phần lưu trữ của LinkedQueue. |
| Lịch sạc | list | thêm cuối O(1) trung bình, tìm/xóa O(n) | Cần giữ thứ tự lượt; mảng động phù hợp với thao tác chèn/xóa theo vị trí. |
| Hoàn tác / làm lại | Hai LinkedStack | push/pop/peek O(1) | LIFO đúng với thao tác gần nhất; thao tác mới xóa lịch sử làm lại. |
| Xe vừa gọi | deque(maxlen=5) | thêm cuối O(1) | Giữ tối đa 5 xe gần nhất, tự loại xe cũ nhất. |
| Tính tiền | Đệ quy theo bậc giá | O(b), b là số bậc | Mỗi lời gọi xử lý một bậc, không dùng vòng lặp/comprehension. |
| Đo hiệu năng | list, LinkedQueue, deque | list pop(0) O(n) mỗi lần; linked/deque lấy đầu O(1) | Dựng dữ liệu trước khi đo, chỉ đo thao tác lấy hết. |

## 2. Big-O các phương thức nghiệp vụ

- `TramSac.xe_den`: O(n) do kiểm tra trùng trên hai hàng.
- `TramSac.goi_xe`: O(1), chỉ kiểm tra đầu hàng và dequeue.
- `TramSac.roi_hang`: O(n), tìm node cần bỏ trong hai hàng.
- `TramSac.so_xe_cho`: O(1) nếu `LinkedQueue.size()` được cài bằng bộ đếm.
- `bo_phien_xong`: O(n), duyệt mỗi phiên đúng một lần và tạo list mới.
- `do_goi_het`: phụ thuộc n; thời gian đo được lưu trong kết quả chạy thực tế bên dưới.

## 3. Số đo FR-09

Chạy `python main.py`, chọn chức năng 10 trên máy cá nhân để ghi số đo thực tế. Không điền số đo giả định vào báo cáo. Khi n tăng gấp đôi, `list.pop(0)` thường tăng nhanh hơn do mỗi lần dịch chuyển các phần tử còn lại; LinkedQueue và deque có thao tác lấy đầu O(1) nên tổng thời gian tăng gần tuyến tính theo n, tùy môi trường chạy.

## 4. Phần AI-0

Theo quy định bài tập, sinh viên tự hoàn thiện và tự giải thích `ctdl.py`, `lich_sac.py`, `test_cua_toi.py`. Cần tự kiểm tra các trường hợp: hàng/ngăn xếp rỗng; một phần tử; xóa đầu/giữa/cuối; lấy hết rồi thêm lại; hoàn tác và làm lại; thao tác mới sau hoàn tác.
