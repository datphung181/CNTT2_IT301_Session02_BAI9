# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `parse_hour(text)` | `text: str`, thời điểm đặt hàng | `int` từ 0 đến 23 (`"20:15"` -> `20`, `"00:05"` -> `0`) | **Bẫy 1** (thừa khoảng trắng, `" 09:05 "`): cắt khoảng trắng, trả về `9`.<br>**Bẫy 2** (sai định dạng hoặc ngoài khoảng: `"24:10"`, `"07:60"`, `"9:05"`, `"ab:cd"`, `""`, `"12-30"`, `"123:4"`): không văng lỗi, trả về `None`. |
| `count_by_hour(times)` | `times: list[str]` | `(counts, invalid_count)`: `counts` là list 24 số nguyên (`counts[h]` là số đơn hợp lệ giờ `h`), `invalid_count` là số dòng lỗi | **Bẫy 1**: cộng đúng vào `counts[h]` sau `strip()`.<br>**Bẫy 2**: mỗi dòng lỗi tăng `invalid_count` thêm 1, không dừng chương trình.<br>**Bẫy 5** (rỗng hoặc toàn dòng lỗi): trả về `([0]*24, invalid_count)`. |
| `peak_hour_message(times)` | `times: list[str]` | `"Giờ cao điểm: HH:00 - HH:59 (X đơn). Bỏ qua Y dòng lỗi."` | **Bẫy 1 và 2**: tính đúng đơn có khoảng trắng, báo đúng `Y`.<br>**Bẫy 3** (nhiều giờ bằng nhau): chọn giờ sớm hơn.<br>**Bẫy 4** (giờ 0..9): luôn định dạng 2 chữ số (`00:00 - 00:59`).<br>**Bẫy 5** (không có đơn hợp lệ): `"Chưa có đơn hàng hợp lệ. Bỏ qua Y dòng lỗi."` |

## 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử

**Vì sao đủ:** một ngày chỉ có 24 khung giờ tròn, và bài toán chỉ cần số đơn của từng khung giờ, không cần phút lẻ hay danh sách từng đơn. Mỗi dòng hợp lệ có giờ `h` chỉ cần `counts[h] += 1`, nên bộ nhớ không đổi, `O(1)`.

**Kịch bản chạy thử:** `times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]`

- 3 dòng lỗi (`"24:10"`, `"07:60"`, `"9:05"`) -> `invalid = 3`.
- Các ô còn lại đều bằng 0.

| Giờ (`h`) | Khung giờ | `counts[h]` | Các dòng hợp lệ |
|---|---|---|---|
| 9 | 09:00 - 09:59 | 1 | `" 09:05 "` |
| 13 | 13:00 - 13:59 | 2 | `"13:30"`, `"13:01"` |
| 20 | 20:00 - 20:59 | 3 | `"20:15"`, `"20:47"`, `"20:59"` |
| 21 | 21:00 - 21:59 | 2 | `"21:02"`, `"21:40"` |

## 3. Các bước kiểm tra trong parse_hour

1. **Xóa khoảng trắng hai đầu:** `cleaned = text.strip()`.
2. **Kiểm tra độ dài và dấu `:`:** nếu `len(cleaned) != 5` hoặc `cleaned[2] != ":"` thì trả về `None`.
3. **Kiểm tra chữ số:** tách `hour_text = cleaned[:2]`, `minute_text = cleaned[3:]`; cả hai phải chỉ gồm chữ số ASCII (`isascii()` và `isdigit()`), nếu không thì trả về `None`.
4. **Đổi sang số và kiểm tra miền giá trị:** nếu `0 <= hour <= 23` và `0 <= minute <= 59` thì trả về `hour`, ngược lại trả về `None`.

**Vì sao phải kiểm tra độ dài, dấu `:` và chữ số trước khi gọi `int()`:**

- Thiếu bước này, các chuỗi sai định dạng như `"9:05"`, `"12-30"`, `"123:4"`, `""` có thể bị cắt lát sai hoặc chấp nhận nhầm.
- Gọi `int()` trên chuỗi không phải số (`"ab"`, `""`) sẽ ném `ValueError` làm dừng chương trình, còn `"+1:05"` lại lọt qua vì `int("+1") == 1`.

## 4. Mã giả của peak_hour_message

```plaintext
HÀM peak_hour_message(times):
    (counts, invalid_count) <- count_by_hour(times)

    peak_hour <- 0
    max_orders <- counts[0]

    CHO hour chạy từ 1 đến 23:
        // Chỉ cập nhật khi LỚN HƠN HẲN (>). Nếu bằng nhau thì giữ peak_hour nhỏ hơn
        // đã ghi nhận trước đó, nhờ vậy luôn chọn khung giờ sớm hơn.
        NẾU counts[hour] > max_orders THÌ:
            max_orders <- counts[hour]
            peak_hour <- hour

    NẾU max_orders == 0 THÌ:
        TRẢ VỀ "Chưa có đơn hàng hợp lệ. Bỏ qua " + invalid_count + " dòng lỗi."

    hh <- peak_hour định dạng 2 chữ số (thêm '0' ở đầu nếu < 10)
    TRẢ VỀ "Giờ cao điểm: " + hh + ":00 - " + hh + ":59 (" + max_orders + " đơn). Bỏ qua " + invalid_count + " dòng lỗi."
```

## 5. Độ phức tạp

Gọi `n = len(times)` (mỗi dòng có độ dài ngắn, hằng số):

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `parse_hour` | `O(1)` | `O(1)` |
| `count_by_hour` | `O(n)` | `O(1)` |
| `peak_hour_message` | `O(n)` | `O(1)` |

**So với cách lưu mọi giờ hợp lệ vào list rồi sắp xếp:**

- **Thời gian:** sắp xếp tốn `O(n log n)`, còn 24 ô đếm chỉ duyệt `times` một lần rồi quét 24 ô, tức `O(n)`.
- **Bộ nhớ phụ:** list tốn `O(n)` (rất tốn RAM với hàng trăm nghìn đơn mỗi gian hàng), còn 24 ô đếm luôn là `O(1)`.

## 6. Thêm khung giờ vắng nhất

- **Cần thêm gì:**
  - Không cần sửa `parse_hour` hay `count_by_hour`, vì `counts[0..23]` đã chứa số đơn của mọi khung giờ.
  - Duyệt `hour` từ 0 đến 23, bỏ qua ô có `counts[hour] == 0`, và tìm `min_orders` cùng `quiet_hour` trong các ô còn lại. Dùng `counts[hour] < min_orders` (nghiêm ngặt) để vẫn ưu tiên giờ sớm hơn khi bằng nhau. Nếu không có ô nào `>= 1` thì vẫn báo chưa có đơn hợp lệ.
- **Độ phức tạp:** không đổi. Quét thêm tối đa 24 ô và thêm 2 biến số nguyên, nên vẫn là `O(n)` thời gian và `O(1)` bộ nhớ phụ.