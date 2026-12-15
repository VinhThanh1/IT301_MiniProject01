"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    """Trả các phép đo mili giây; dữ liệu được dựng trước khi bắt đầu đo."""
    ket_qua = []
    for n in cac_n:
        ds = list(range(n))
        hang = LinkedQueue()
        for gia_tri in range(n):
            hang.enqueue(gia_tri)
        dq = deque(range(n))

        def lay_list():
            while ds:
                ds.pop(0)

        def lay_linked():
            while not hang.is_empty():
                hang.dequeue()

        def lay_deque():
            while dq:
                dq.popleft()

        ms_list = timeit.timeit(lay_list, number=1) * 1000
        ms_linked = timeit.timeit(lay_linked, number=1) * 1000
        ms_deque = timeit.timeit(lay_deque, number=1) * 1000
        ket_qua.append((n, round(ms_list, 1), round(ms_linked, 1), round(ms_deque, 1)))
    return ket_qua
