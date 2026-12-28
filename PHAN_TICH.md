# Phân tích và thiết kế: cước taxi Vinasun

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem bảng cước** | Lựa chọn `"1"` (`str`) | In bảng 4 bậc cước của loại xe hiện tại qua `show_table(car)`. | Sau khi đổi sang xe 7 chỗ, xem lại sẽ hiển thị đơn giá mới của xe 7 chỗ. |
| **2. Chọn loại xe** | Lựa chọn `"2"` (`str`), loại xe `"4"` hoặc `"7"` (`str`) | Đổi `car` và in `Đang tính cho xe <4/7> chỗ`. | Nhập khác `"4"`/`"7"` (như `"5"`): `Lỗi: Loại xe phải là 4 hoặc 7`, giữ nguyên loại xe cũ. |
| **3. Tính cước một chuyến** | Lựa chọn `"3"` (`str`), quãng đường `km` (`str`) | `<km> \| bậc <b> \| <cước>` theo cước lũy tiến của xe đang chọn. | - Đúng ngưỡng (Bẫy 1 — `1`, `10`, `30`): thuộc bậc dưới; vượt `0.1 km` (`10.1`) mới lên bậc trên.<br>- Quãng đường sai (Bẫy 2 — `0`, `1000`, `12.55`, `1,5`, `5.`, chữ): `Lỗi: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân`. |
| **4. Tính cước nhiều chuyến** | Lựa chọn `"4"` (`str`), chuỗi các quãng đường cách nhau `;` | In lần lượt từng chuyến và dòng `Tổng <n> chuyến: <tổng cước>`. | - Chuỗi chỉ có dấu `;`/khoảng trắng: `Lỗi: Chưa nhập chuyến nào`.<br>- Có 1 chuyến sai (Bẫy 4): `Lỗi: Chuyến thứ <k>: <lỗi>` và không in gì thêm (kể cả các chuyến khác hay dòng tổng).<br>- 100.000 chuyến (Bẫy 5): tính dưới 2 giây. |
| **5. Thoát** | Lựa chọn `"5"` (`str`) | In `Tạm biệt!` và kết thúc chương trình. | Nhập lựa chọn menu ngoài `1..5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` (chương trình không dừng). |

## 2. Luồng chương trình và menu phụ

```text
B1: Khởi tạo car = "4" (mặc định xe 4 chỗ).
B2: Lặp vô hạn:
    - Gọi show_menu(car) hiển thị tiêu đề theo loại xe và 5 chức năng.
    - Đọc lựa chọn choice từ bàn phím.
    - choice == "1": gọi show_table(car).
    - choice == "2" (menu phụ): hiện lựa chọn "1. Xe 4 chỗ  2. Xe 7 chỗ", đọc chuỗi,
      gọi check_car trong try/except ValueError -> hợp lệ cập nhật car và in
      "Đang tính cho xe <4/7> chỗ", sai in "Lỗi: ...".
    - choice == "3": đọc quãng đường -> gọi parse_km, tier_of, fare trong try/except
      ValueError -> hợp lệ in "<km> | bậc <bậc> | <cước>", lỗi in "Lỗi: ...".
    - choice == "4": đọc chuỗi nhiều chuyến -> gọi many_trips(car, text) trong try/except
      ValueError -> hợp lệ mới bắt đầu in danh sách và tổng cước, lỗi chỉ in "Lỗi: ...".
    - choice == "5": in "Tạm biệt!" và thoát vòng lặp.
    - Khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.".
```

## 3. `bisect_left` hay `bisect_right`: bảng bậc

- Với `LIMITS = [10, 100, 300]` (tương ứng `1.0`, `10.0`, `30.0` km) và quy tắc **"ngưỡng thuộc bậc dưới"** ("đến 10 km" gồm 10 km), ta phải chọn **`bisect_left(LIMITS, tenths)`**:
  - `bisect_left` trả về chỉ số chèn **bên trái** phần tử bằng `tenths`, nên khi `tenths` bằng đúng ngưỡng `LIMITS[k]`, hàm trả về `k` (tức thuộc bậc `k`, là bậc dưới).
  - Ngược lại, `bisect_right` chèn **bên phải** phần tử bằng `tenths`, làm `tenths == LIMITS[k]` nhảy lên `k + 1` (đẩy nhầm ngưỡng sang bậc trên).

| Quãng đường (`km`) | Giá trị `tenths` (0,1 km) | `bisect_left(LIMITS, tenths)` (Đúng — Bậc `1..4`) | `bisect_right(LIMITS, tenths)` (Sai — Bậc `1..4`) |
|---|---|---|---|
| `1.0` | `10` | `0` (Bậc 1) | `1` (Bậc 2 — **Sai**) |
| `1.1` | `11` | `1` (Bậc 2) | `1` (Bậc 2) |
| `10.0` | `100` | `1` (Bậc 2) | `2` (Bậc 3 — **Sai**) |
| `10.1` | `101` | `2` (Bậc 3) | `2` (Bậc 3) |
| `30.0` | `300` | `2` (Bậc 3) | `3` (Bậc 4 — **Sai**) |
| `30.1` | `301` | `3` (Bậc 4) | `3` (Bậc 4) |

## 4. Cước lũy tiến: giải thuật, chạy tay 12.5 km

### Giải thuật tính `fare(car, tenths)`
- **B1:** Lấy bảng đơn giá `rates = RATES[car]`; đặt `total_fare = 0`, cận dưới `low = 0`.
- **B2:** Duyệt từng bậc `tier_idx` từ `0` đến `len(rates) - 1`:
  - Nếu `tenths <= low`: dừng sớm vì quãng đường không đi vào bậc này.
  - Xác định cận trên `upper = LIMITS[tier_idx]` (với bậc cuối cùng không giới hạn thì `upper = tenths`).
  - Phần quãng đường (theo đơn vị `0,1 km`) thuộc bậc này: `segment = min(tenths, upper) - low`.
  - Cộng dồn tiền bậc vào tổng: `total_fare += segment * rates[tier_idx] // 10`.
  - Cập nhật `low = upper` cho bậc kế tiếp.
- **B3:** Trả về `total_fare`.

### Chạy tay chuyến `12.5 km` (`tenths = 125`) với xe 4 chỗ (`RATES["4"] = [12000, 15800, 13600, 11000]`)
- **Bậc 1** (`0` đến `10`, tức `1.0 km`): `segment = min(125, 10) - 0 = 10` $\rightarrow$ `10 * 12000 // 10 = 12.000đ`. Cập nhật `low = 10`.
- **Bậc 2** (`10` đến `100`, tức `9.0 km`): `segment = min(125, 100) - 10 = 90` $\rightarrow$ `90 * 15800 // 10 = 142.200đ`. Cập nhật `low = 100`.
- **Bậc 3** (`100` đến `300`, tức `2.5 km`): `segment = min(125, 300) - 100 = 25` $\rightarrow$ `25 * 13600 // 10 = 34.000đ`. Cập nhật `low = 300`.
- **Bậc 4** (`> 300`): `125 <= 300` nên dừng.
- **Tổng cước:** `12.000 + 142.200 + 34.000 = 188.200đ` (`12.5 km | bậc 3 | 188.200đ`).

### Vì sao lưu theo đơn vị `0,1 km` thay vì số thực (`float`)
- Số thực dấu phẩy động (`float`) biểu diễn nhị phân không chính xác nhiều phân số thập phân (ví dụ `0.1 + 0.2 == 0.30000000000000004` hoặc `12.5 - 10.0`, phép nhân/chia có thể lệch biên `<=` ở đúng `10.0` hoặc `30.0`, hoặc sai làm tròn tiền).
- Lưu bằng số nguyên theo đơn vị `0,1 km` (`125` thay cho `12.5`) giúp mọi phép so sánh ngưỡng trong `bisect_left` và phép tính tiền nguyên hoàn toàn chính xác 100%, không sai số.

## 5. Thêm bậc mới; Big-O

- **Khi thêm một bậc mới vào bảng cước:**
  - **Với `bisect` + bảng dữ liệu:** Chỉ cần chèn thêm **1 giá trị ngưỡng** vào `LIMITS` (ví dụ `LIMITS = [10, 100, 300, 500]`) và thêm **1 đơn giá** tương ứng vào `RATES["4"]`, `RATES["7"]` — toàn bộ các hàm `tier_of`, `fare`, `show_table` tự hoạt động mà **không phải sửa câu lệnh điều kiện `if ... elif` nào**.
  - **Với chuỗi `if ... elif` cũ:** Phải chèn nhánh điều kiện mới, chỉnh lại cận trên/cận dưới ở các nhánh liền kề và sửa lại cả công thức cước lũy tiến dễ nhầm dấu `<` với `<=`.
- **Độ phức tạp Big-O của tra bậc (`tier_of`):** Thời gian **$O(\log k)$** (với $k = \text{len}(\text{LIMITS}) = 3$, thực tế tối đa 2 lần so sánh — xem như $O(1)$ theo số bậc cố định), bộ nhớ phụ **$O(1)$**.
