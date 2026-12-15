"""Phần 1 (AI-0): thư viện cấu trúc dữ liệu tuyến tính của VoltGo.

LinkedQueue và LinkedStack lưu dữ liệu bằng các Node nối nhau; không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    """Hàng đợi: vào ở cuối (tail), ra ở đầu (head)."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. List các giá trị từ đầu đến cuối hàng."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng, O(1)."""
        # HOAN_THIEN
        nut_moi = Node(value)
        if self.head is None:
            self.head = nut_moi
        else:
            self.tail.next = nut_moi
        self.tail = nut_moi
        self._size += 1
    
    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng, O(1). Rỗng báo IndexError("hàng đợi rỗng")."""
        # HOAN_THIEN
        if self.head is None:
            raise IndexError ("hàng đợi rỗng")
        gia_tri = self.head
        self.head = gia_tri.next
        self._size -= 1
        if self.head is None:
            self.tail = None
        return gia_tri.value

    def size(self):
        """Số phần tử, O(1)."""
        # HOAN_THIEN
        return self._size

    def roi_hang(self, value):
        """Bỏ node đầu tiên có giá trị value, trả True; không có thì trả False, hàng giữ nguyên."""
        # HOAN_THIEN
        nut_truoc = None
        nut_hien_tai = self.head
        while nut_hien_tai is not None and nut_hien_tai.value != value:
            nut_truoc = nut_hien_tai
            nut_hien_tai = nut_hien_tai.next
        if nut_hien_tai is None:
            return False
        if nut_truoc is None:
            self.head = nut_hien_tai.next
        else:
            nut_truoc.next = nut_hien_tai.next
        if nut_hien_tai is self.tail:
            self.tail = nut_truoc
        self._size -= 1
        return True

         

class LinkedStack:
    """Ngăn xếp: thêm và lấy ở đầu danh sách liên kết (head là đỉnh)."""

    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def push(self, value):
        """Đặt value lên đỉnh, O(1)."""
        # HOAN_THIEN
        nut_moi = Node(value)
        nut_moi.next = self.head
        self.head = nut_moi
        self._size += 1


    def pop(self):
        """Lấy và trả về giá trị ở đỉnh, O(1). Rỗng báo IndexError("ngăn xếp rỗng")."""
        # HOAN_THIEN
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")
        gia_tri = self.head.value
        self.head = self.head.next
        self._size -= 1
        return gia_tri

    def peek(self):
        """Giá trị ở đỉnh, không lấy ra. Rỗng báo IndexError("ngăn xếp rỗng")."""
        # HOAN_THIEN
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")
        gia_tri = self.head.value
        return gia_tri

    def size(self):
        """Số phần tử, O(1)."""
        # HOAN_THIEN
        return self._size


    def clear(self):
        """Bỏ hết phần tử, O(1)."""
        # HOAN_THIEN
        self.head = None
        self._size = 0
