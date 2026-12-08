# Phân tích lỗi: tính năng "Phát ngay"

## 1. Vì sao số bài thành 5 sau lần gọi đầu? Thiếu dòng lệnh nào?

Lệnh `playlist.add_first(code)` làm `size` tăng thêm 1. Tuy nhiên, trước đó chương trình đã gỡ node ZM003 nhưng không giảm `size`.

Cần bổ sung:

```python
playlist.size -= 1
```

trước khi gọi `add_first(code)`.

## 2. Lần gọi thứ hai: tail trỏ tới node nào sau khi gỡ? Lệnh cần thêm

Sau khi gỡ ZM004, `tail` vẫn trỏ tới node ZM004 đã bị tách khỏi danh sách.

Cần thêm lệnh:

```python
playlist.tail = prev
```

khi node bị gỡ chính là node cuối.

## 3. Lần gọi thứ ba: vì sao có hai bài ZM004?

Vòng `while` chỉ kiểm tra `prev.next`, không kiểm tra node `head`.

Vì ZM004 đã ở đầu danh sách nên không được nhận diện. Chương trình vẫn gọi `add_first("ZM004")`, tạo thêm một bài ZM004.

## 4. Lần gọi với ZM999: vì sao bài vẫn được thêm và hàm trả True?

Vòng `while` kết thúc khi `prev.next` bằng None, tức là đã duyệt hết danh sách nhưng không tìm thấy ZM999.

Do chương trình không kiểm tra trường hợp không tìm thấy mà vẫn gọi `add_first(code)` và trả về `True` nên ZM999 vẫn được thêm vào.

## 5. Vì sao ZM005 không xuất hiện?

Vì `tail` vẫn trỏ tới node ZM004 đã bị gỡ trước đó. Khi `add_last("ZM005")` chạy, ZM005 được nối vào node không còn thuộc danh sách bắt đầu từ `head`, nên không hiển thị khi duyệt từ `head`.

## 6. Vì sao danh sách rỗng báo AttributeError?

Danh sách rỗng có `playlist.head = None`, nên `prev = playlist.head` cũng bằng None.

Khi kiểm tra `prev.next`, Python báo lỗi vì None không có thuộc tính `next`.

## 7. Các trường hợp play_now phải kiểm tra và giá trị trả về

| **Trường hợp** | **Việc cần làm**                                     | **Trả về** |
| -------------- | ---------------------------------------------------- | ---------- |
| Danh sách rỗng | Không thực hiện thao tác                             | False      |
| Bài đã ở đầu   | Giữ nguyên danh sách                                 | True       |
| Bài ở giữa     | Gỡ node, giảm size, thêm node lên đầu                | True       |
| Bài ở cuối     | Gỡ node, cập nhật tail, giảm size, thêm node lên đầu | True       |
| Không có bài   | Giữ nguyên danh sách                                 | False      |

## 8. Big-O thời gian của play_now và lý do

Độ phức tạp thời gian: **O(n)**.

Vì hàm phải duyệt danh sách để tìm bài hát cần chuyển lên đầu. Trong trường hợp xấu nhất phải duyệt toàn bộ n node. Các thao tác thay đổi liên kết node và cập nhật thuộc tính chỉ mất O(1).
