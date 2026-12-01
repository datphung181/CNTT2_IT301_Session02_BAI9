"""Tìm khung giờ cao điểm đặt hàng của gian hàng trên Shopee."""


def parse_hour(text):
    """Trả về giờ (số nguyên 0..23) của chuỗi thời điểm dạng "HH:MM", hoặc None nếu chuỗi không hợp lệ (xem đề, mục 2.1)."""
    # Xử lý trên một chuỗi ngắn cố định -> thời gian O(1), bộ nhớ phụ O(1)
    cleaned = text.strip()
    if len(cleaned) != 5 or cleaned[2] != ":":
        return None

    hour_text = cleaned[:2]
    minute_text = cleaned[3:]
    if not (
        hour_text.isascii()
        and hour_text.isdigit()
        and minute_text.isascii()
        and minute_text.isdigit()
    ):
        return None

    hour = int(hour_text)
    minute = int(minute_text)
    if 0 <= hour <= 23 and 0 <= minute <= 59:
        return hour
    return None


def count_by_hour(times):
    """Trả về (list 24 số đếm đơn theo giờ, số dòng không hợp lệ) (xem đề, mục 2.2)."""
    # Cấp phát đúng 24 ô đếm cố định cho 24 giờ trong ngày -> bộ nhớ phụ O(1)
    counts = [0] * 24
    invalid_count = 0

    # Duyệt qua danh sách đúng một lần -> thời gian O(n) với n = len(times)
    for raw_time in times:
        hour = parse_hour(raw_time)
        if hour is None:
            invalid_count += 1
        else:
            counts[hour] += 1

    return counts, invalid_count


def peak_hour_message(times):
    """Trả về thông báo khung giờ cao điểm (xem đề, mục 2.3)."""
    counts, invalid_count = count_by_hour(times)

    # Quét cố định 24 ô đếm từ 0 đến 23 -> thời gian O(1), bộ nhớ phụ O(1)
    peak_hour = 0
    max_orders = counts[0]
    for hour in range(1, 24):
        # Dùng phép so sánh > nghiêm ngặt để giữ giờ sớm hơn khi số đơn bằng nhau
        if counts[hour] > max_orders:
            max_orders = counts[hour]
            peak_hour = hour

    if max_orders == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid_count} dòng lỗi."

    return (
        f"Giờ cao điểm: {peak_hour:02d}:00 - {peak_hour:02d}:59 "
        f"({max_orders} đơn). Bỏ qua {invalid_count} dòng lỗi."
    )


if __name__ == "__main__":
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]
    print("parse_hour(\" 09:05 \"):", parse_hour(" 09:05 "), "| parse_hour(\"24:10\"):", parse_hour("24:10"))
    counts, invalid = count_by_hour(times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid)
    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "23:59", "00:40"]))
    print(peak_hour_message(["25:00", "ab:cd"]))
    print(peak_hour_message([]))
