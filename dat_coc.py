"""Nghiệp vụ danh sách đặt cọc trước điện thoại mới của CellphoneS.

Danh sách là danh sách liên kết đơn có head (khách đặt sớm nhất), tail (khách cuối). Mỗi node giữ mã khách "KH" + 3 chữ số.
Vị trí người dùng nhập đếm từ 1; chỉ số trong lớp đếm từ 0. Không dùng list Python để lưu danh sách.
"""
import re

PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    """Danh sách liên kết đơn có head, tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Có sẵn. Chuỗi dạng "A -> B -> None"."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def _node_at(self, index):
        """Node ở chỉ số index (đếm từ 0), trả về None nếu ngoài phạm vi."""
        if index < 0:
            return None
        current = self.head
        while current is not None and index > 0:
            current = current.next
            index -= 1
        return current

    def count(self):
        """Số node, đếm bằng cách duyệt từ head."""
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def add_last(self, value):
        """Thêm value vào cuối (sau tail)."""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
        else:
            self.tail.next = new_node
        self.tail = new_node

    def get(self, index):
        """Giá trị của node thứ index (đếm từ 0); ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        node = self._node_at(index)
        if node is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        return node.value

    def insert_at(self, index, value):
        """Chèn value để nó đứng ở chỉ số index (0 là trước head, count() là sau tail); ngoài 0..count() báo IndexError("Chỉ số ngoài phạm vi")."""
        if index == 0:
            self.head = Node(value, self.head)
            if self.tail is None:
                self.tail = self.head
            return
        previous = self._node_at(index - 1)
        if previous is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        previous.next = Node(value, previous.next)
        if previous is self.tail:
            self.tail = previous.next

    def remove_at(self, index):
        """Xóa node ở chỉ số index, trả về giá trị; ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index == 0 and self.head is not None:
            removed = self.head
            self.head = removed.next
            if self.head is None:
                self.tail = None
            return removed.value
        previous = self._node_at(index - 1)
        if previous is None or previous.next is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        removed = previous.next
        previous.next = removed.next
        if removed is self.tail:
            self.tail = previous
        return removed.value


def make_list():
    """Có sẵn. Danh sách mẫu KH101 đến KH105."""
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers


def check_code(customers, text):
    """Mã khách viết hoa, bỏ khoảng trắng; sai dạng báo ValueError("Mã khách phải có dạng KH và 3 chữ số"),
    đã có báo ValueError("Khách <mã> đã có trong danh sách")."""
    code = text.strip().upper()
    if not re.fullmatch(r"KH[0-9]{3}", code):
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")
    current = customers.head
    while current is not None:
        if current.value == code:
            raise ValueError(f"Khách {code} đã có trong danh sách")
        current = current.next
    return code


def parse_position(text, largest):
    """Vị trí (số nguyên 1..largest). Không phải số nguyên: ValueError("Vị trí phải là số nguyên");
    ngoài khoảng: ValueError("Vị trí phải từ 1 đến <largest>")."""
    try:
        position = int(text.strip())
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên") from None
    if not 1 <= position <= largest:
        raise ValueError(f"Vị trí phải từ 1 đến {largest}")
    return position


def deposit(customers, text):
    """Khách đặt cọc: thêm vào cuối; trả về (mã, vị trí)."""
    code = check_code(customers, text)
    customers.add_last(code)
    return code, customers.count()


def prioritize(customers, text, position_text):
    """Chèn khách ưu tiên vào vị trí 1..count()+1; trả về (mã, vị trí). Kiểm tra mã trước, vị trí sau."""
    code = check_code(customers, text)
    position = parse_position(position_text, customers.count() + 1)
    customers.insert_at(position - 1, code)
    return code, position


def cancel_at(customers, position_text):
    """Hủy suất ở vị trí 1..count(); trả về (mã, vị trí). Danh sách rỗng báo ValueError("Danh sách đặt cọc đang trống")."""
    if customers.head is None:
        raise ValueError("Danh sách đặt cọc đang trống")
    position = parse_position(position_text, customers.count())
    return customers.remove_at(position - 1), position


def page(customers, start_text):
    """Tối đa PAGE_SIZE khách từ vị trí start (1..count()): list các cặp (vị trí, mã)."""
    if customers.head is None:
        raise ValueError("Danh sách đặt cọc đang trống")
    start = parse_position(start_text, customers.count())
    current = customers.head
    for _ in range(start - 1):
        current = current.next
    rows = []
    while current is not None and len(rows) < PAGE_SIZE:
        rows.append((start + len(rows), current.value))
        current = current.next
    return rows
