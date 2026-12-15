from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def kiem_tra_loi(kieu, thong_bao, ham):
    try:
        ham()
    except kieu as loi:
        assert str(loi) == thong_bao
    else:
        assert False, f"Cần báo {kieu.__name__}: {thong_bao}"


def kiem_tra_hang(hang, gia_tri):
    nut = hang.head
    nut_cuoi = None
    for gia_tri_mong_doi in gia_tri:
        assert nut is not None and nut.value == gia_tri_mong_doi
        nut_cuoi = nut
        nut = nut.next
    assert nut is None
    assert hang.tail is nut_cuoi
    assert hang.size() == len(gia_tri)
    assert hang.is_empty() == (len(gia_tri) == 0)


def test_queue_rong_va_lay_het_roi_them_lai():
    hang = LinkedQueue()
    kiem_tra_hang(hang, [])
    kiem_tra_loi(IndexError, "hàng đợi rỗng", hang.dequeue)
    kiem_tra_loi(IndexError, "hàng đợi rỗng", hang.peek)
    hang.enqueue("A")
    assert hang.dequeue() == "A"
    kiem_tra_hang(hang, [])
    hang.enqueue("B")
    kiem_tra_hang(hang, ["B"])
    assert hang.dequeue() == "B"
    kiem_tra_hang(hang, [])


def test_queue_vao_truoc_ra_truoc_va_peek():
    hang = LinkedQueue()
    hang.enqueue(0)
    hang.enqueue("B")
    assert hang.peek() == 0
    kiem_tra_hang(hang, [0, "B"])
    assert hang.dequeue() == 0
    hang.enqueue("C")
    assert hang.to_list() == ["B", "C"]
    assert hang.dequeue() == "B"
    assert hang.dequeue() == "C"
    kiem_tra_hang(hang, [])


def test_queue_roi_dau_va_chi_bo_nut_dau_tien():
    hang = LinkedQueue()
    for gia_tri in ("A", "B", "A", "C"):
        hang.enqueue(gia_tri)
    assert hang.roi_hang("A") is True
    kiem_tra_hang(hang, ["B", "A", "C"])
    assert hang.roi_hang("A") is True
    kiem_tra_hang(hang, ["B", "C"])


def test_queue_roi_o_giua_va_cuoi_roi_them():
    hang = LinkedQueue()
    for gia_tri in ("A", "B", "C"):
        hang.enqueue(gia_tri)
    assert hang.roi_hang("B") is True
    kiem_tra_hang(hang, ["A", "C"])
    assert hang.roi_hang("C") is True
    kiem_tra_hang(hang, ["A"])
    hang.enqueue("D")
    kiem_tra_hang(hang, ["A", "D"])


def test_queue_khong_thay_va_roi_nut_duy_nhat():
    hang = LinkedQueue()
    assert hang.roi_hang("Z") is False
    hang.enqueue("A")
    assert hang.roi_hang("Z") is False
    kiem_tra_hang(hang, ["A"])
    assert hang.roi_hang("A") is True
    kiem_tra_hang(hang, [])
    hang.enqueue("B")
    assert hang.head is hang.tail
    kiem_tra_hang(hang, ["B"])


def test_stack_lifo_peek_va_loi_rong():
    stack = LinkedStack()
    kiem_tra_loi(IndexError, "ngăn xếp rỗng", stack.pop)
    kiem_tra_loi(IndexError, "ngăn xếp rỗng", stack.peek)
    stack.push("A")
    stack.push(0)
    assert stack.peek() == 0
    assert stack.peek() == 0 and stack.size() == 2
    assert stack.pop() == 0
    assert stack.pop() == "A"
    assert stack.head is None and stack.size() == 0


def test_stack_clear_va_push_lai():
    stack = LinkedStack()
    stack.clear()
    assert stack.is_empty() and stack.size() == 0
    stack.push("A")
    stack.push("B")
    stack.clear()
    assert stack.head is None and stack.is_empty() and stack.size() == 0
    stack.push("C")
    assert stack.pop() == "C" and stack.size() == 0


def test_lich_huy_va_hoan_tac_giu_dung_vi_tri():
    for bien_so, vi_tri in (("A", 0), ("B", 1), ("C", 2)):
        lich = LichSac()
        for xe in ("A", "B", "C"):
            lich.dat_lich(xe)
        con_lai = [xe for xe in ("A", "B", "C") if xe != bien_so]
        assert lich.huy_lich(bien_so) is True
        assert lich.ds_lich == con_lai
        assert lich._lich_su.peek() == ("huy", bien_so, vi_tri)
        assert lich.hoan_tac() == bien_so
        assert lich.ds_lich == ["A", "B", "C"]
        assert lich._lam_lai.peek() == ("huy", bien_so, vi_tri)
        assert lich.lam_lai() == bien_so
        assert lich.ds_lich == con_lai


def test_lich_hoan_tac_va_lam_lai_nhieu_lan():
    lich = LichSac()
    assert lich.hoan_tac() is None and lich.lam_lai() is None
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.huy_lich("A") is True
    assert lich.hoan_tac() == "A" and lich.ds_lich == ["A", "B"]
    assert lich.hoan_tac() == "B" and lich.ds_lich == ["A"]
    assert lich.hoan_tac() == "A" and lich.ds_lich == []
    assert lich.hoan_tac() is None
    assert lich.lam_lai() == "A" and lich.ds_lich == ["A"]
    assert lich.lam_lai() == "B" and lich.ds_lich == ["A", "B"]
    assert lich.lam_lai() == "A" and lich.ds_lich == ["B"]
    assert lich.lam_lai() is None


def test_dat_moi_sau_hoan_tac_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.hoan_tac() == "B"
    lich.dat_lich("C")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["A", "C"]


def test_huy_moi_sau_hoan_tac_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.hoan_tac() == "B"
    assert lich.huy_lich("A") is True
    assert lich.lam_lai() is None
    assert lich.ds_lich == []


def test_dat_trung_va_huy_khong_thay_giu_duoc_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.hoan_tac() == "B"

    kiem_tra_loi(ValueError, "Xe đã có lịch sạc", lambda: lich.dat_lich("A"))
    assert lich.huy_lich("Z") is False
    assert lich.ds_lich == ["A"]
    assert lich._lich_su.size() == 1
    assert lich._lam_lai.size() == 1
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "B"]
