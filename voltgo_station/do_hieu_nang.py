"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    """Với từng n: dựng sẵn (không tính giờ) list, LinkedQueue, deque có n phần tử; đo (ms) việc lấy hết
    từ đầu bằng pop(0), dequeue(), popleft() (mỗi cách đo 1 lần bằng timeit, number=1).
    Trả về list bộ (n, ms_list, ms_linked, ms_deque), mỗi số làm tròn 1 chữ số thập phân."""
    # HOAN_THIEN
    def lay_het_list(ds):
        while ds:
            ds.pop(0)

    def lay_het_linked(hang):
        while not hang.is_empty():
            hang.dequeue()

    def lay_het_deque(hang):
        while hang:
            hang.popleft()

    ket_qua = []
    for n in cac_n:
        ds = [0] * n
        linked = LinkedQueue()
        for gia_tri in ds:
            linked.enqueue(gia_tri)
        hang_deque = deque(ds)

        giay_linked = timeit.timeit(lambda: lay_het_linked(linked), number=1)
        giay_deque = timeit.timeit(lambda: lay_het_deque(hang_deque), number=1)
        giay_list = timeit.timeit(lambda: lay_het_list(ds), number=1)
        ket_qua.append((
            n,
            round(giay_list * 1000, 1),
            round(giay_linked * 1000, 1),
            round(giay_deque * 1000, 1),
        ))
    return ket_qua
