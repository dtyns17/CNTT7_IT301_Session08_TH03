# Phân tích và thiết kế: đặt cọc CellphoneS

Ký hiệu: n là số khách hiện tại, k là vị trí người dùng nhập (đếm từ 1). Chỉ số trong lớp là k - 1.

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1.1 Xem toàn bộ | Cách xem `1` (chuỗi) | `KH101 -> ... -> None` và `Tổng: <n> khách` | Danh sách rỗng: `None`, `Tổng: 0 khách` |
| 1.2 Xem một trang | Cách xem `2`, vị trí k từ 1 đến n (chuỗi, đổi sang int) | Tối đa 3 dòng `<vị trí>. <mã>`; k = n - 1 chỉ có 2 dòng, k = n có 1 dòng | `Lỗi: Vị trí phải là số nguyên`, `Lỗi: Vị trí phải từ 1 đến <n>`, `Lỗi: Danh sách đặt cọc đang trống` |
| 2. Đặt cọc | Mã khách (chuỗi, bỏ khoảng trắng hai đầu, viết hoa) | `Đã nhận cọc của <mã>, vị trí <n+1>.` | `Lỗi: Mã khách phải có dạng KH và 3 chữ số`, `Lỗi: Khách <mã> đã có trong danh sách` |
| 3. Chèn ưu tiên | Mã khách, vị trí k từ 1 đến n + 1 | `Đã chèn <mã> vào vị trí <k>.` | Kiểm tra mã trước (như chức năng 2), sau đó `Lỗi: Vị trí phải là số nguyên` hoặc `Lỗi: Vị trí phải từ 1 đến <n+1>` |
| 4. Hủy suất | Vị trí k từ 1 đến n | `Đã hủy suất của <mã> (vị trí <k>).` | `Lỗi: Danh sách đặt cọc đang trống`, `Lỗi: Vị trí phải là số nguyên`, `Lỗi: Vị trí phải từ 1 đến <n>` |
| 5. Thoát | `5` | `Đã lưu danh sách đặt cọc. Tạm biệt!` | |
| Menu sai | Chuỗi bất kỳ | | Menu phụ: `Lựa chọn không hợp lệ.`; menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Danh sách chỉ được giữ trong bộ nhớ khi chương trình chạy; câu "Đã lưu" là thông báo theo đề, chương trình không ghi tệp.

## 2. Luồng chương trình

```text
customers = make_list()
LẶP:
    in menu chính, đọc lựa chọn
    THỬ:
        1: đọc cách xem
               "1": in to_text và tổng số khách
               "2": đọc vị trí, in các dòng do page trả về
               khác: báo lựa chọn không hợp lệ
        2: đọc mã, gọi deposit, in kết quả
        3: đọc mã, đọc vị trí, gọi prioritize, in kết quả
        4: đọc vị trí, gọi cancel_at, in kết quả
        5: thoát vòng lặp
        khác: báo lựa chọn không hợp lệ
    NẾU có ValueError: in "Lỗi: <thông báo>"
in lời tạm biệt
```

Khi gặp Ctrl+C hoặc hết dữ liệu nhập (EOF), chương trình cũng thoát êm, không in traceback.

## 3. Sơ đồ con trỏ khi chèn, hủy

Danh sách ban đầu:

```text
head                                          tail
 |                                             |
 v                                             v
KH101 -> KH102 -> KH103 -> KH104 -> KH105 -> None
```

### Chèn vào vị trí 1

```text
new.next = head
head = new

head                          tail
 |                             |
 v                             v
NEW -> KH101 -> KH102 -> ... KH105 -> None
```

Chỉ `new.next` được gán và `head` đổi. `tail` giữ nguyên. Nếu danh sách rỗng thì `head = tail = new`.

### Chèn vào giữa (vị trí 3)

```text
previous = node ở vị trí 2 (KH102)
new.next = previous.next
previous.next = new

KH101 -> KH102    KH103 -> KH104 -> KH105 -> None
           |        ^
           v        |
          NEW ------+
```

`KH102.next` đổi sang NEW, `NEW.next` trỏ tới KH103. `head`, `tail` giữ nguyên.

### Chèn vào vị trí n + 1

```text
previous = tail (KH105)
previous.next = new
tail = new

head                                      tail
 |                                         |
 v                                         v
KH101 -> KH102 -> ... -> KH105 -> NEW -> None
```

`KH105.next` đổi sang NEW và `tail` chuyển sang NEW.

### Hủy vị trí n

```text
previous = node ở vị trí n - 1 (KH104)
previous.next = None
tail = previous

head                              tail
 |                                 |
 v                                 v
KH101 -> KH102 -> KH103 -> KH104 -> None        KH105 (bị gỡ)
```

`KH104.next` thành `None` và `tail` lùi về KH104. Nếu n = 1 thì `head = tail = None`.

### Hủy vị trí 1

`head = head.next`. Nếu `head` thành `None` thì `tail` cũng bằng `None`.

## 4. Số node đi qua và Big-O

Số node đi qua được tính là số node con trỏ duyệt tới trong chính phương thức đó.

| Phương thức | Số node đi qua (vị trí k) | Big-O |
|---|---|---|
| `get` | k node (từ head đến node k) | O(k), xấu nhất O(n) |
| `insert_at` | k = 1: 0 node; k > 1: k - 1 node (đến node đứng trước), kể cả k = n + 1 | O(k), ở đầu O(1), xấu nhất O(n) |
| `remove_at` | k = 1: 1 node; k > 1: k - 1 node đến node đứng trước, đọc thêm node bị xóa | O(k), ở đầu O(1), xấu nhất O(n) |
| `page` | n node để đếm, thêm tối đa k + 2 node để đến trang và lấy 3 khách | O(n) |

`add_last` dùng `tail` nên là O(1). `insert_at(n, value)` vẫn đi từ head nên là O(n).

Các số trên chỉ tính riêng phương thức. Cả thao tác nghiệp vụ còn phải kiểm tra trùng mã và đếm số khách, nên `deposit`, `prioritize`, `cancel_at` đều là O(n).

Hủy node cuối vẫn là O(n) dù có `tail`, vì danh sách liên kết đơn không đi ngược được, phải duyệt từ head để tìm node đứng trước.

## 5. So với list Python

| Thao tác chèn ở vị trí 1 | Chi phí |
|---|---|
| Danh sách liên kết đơn | O(1): tạo một node, gán `next` và `head`, không dời phần tử nào |
| List Python (`insert(0, x)`) | O(n): phải dời cả n phần tử sang phải một ô |

Ngược lại, list Python truy cập theo chỉ số trong O(1), còn danh sách liên kết phải duyệt O(n). Danh sách liên kết cũng tốn thêm bộ nhớ cho con trỏ `next` ở mỗi node.
