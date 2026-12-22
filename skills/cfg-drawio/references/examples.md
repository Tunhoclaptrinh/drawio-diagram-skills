# Ví dụ và ánh xạ

Các ví dụ dưới đây là tình huống minh họa độc lập, không phải minh chứng thực thi một dự án. Mở `assets/examples.drawio` trong thư mục skill.

## Trang CFG — một nhánh, CC = 2

```python
def outcome(allowed):
    # 1 entry
    if allowed:           # 2
        value = "allow"   # 3
    else:
        value = "deny"    # 4
    return value          # 5
```

N = 5, E = 5, CC = 2. Hai đường 1-2-3-5 và 1-2-4-5 ứng với True/False. Chỉ là lựa chọn đường cho hàm minh họa.

## Trang Loop — vòng lặp và nhánh trong thân, CC = 3

```python
def sum_positive(values):
    total = 0             # 1
    for value in values:  # 2: còn phần tử?
        if value > 0:     # 3
            total += value  # 4
    return total          # 5
```

N = 5, E = 6, CC = 3. Nút 2 gộp thao tác iterator và kiểm còn phần tử; không mô tả exception. Các đầu vào hữu ích: [] → 0, [-2] → 0, [3] → 3, [3,-2,4] → 7. Ví dụ này giải thích empty loop, nhánh T/F và lặp nhiều lần; không tuyên bố đã chạy ứng dụng.

## Trang Short circuit — a and b, CC = 3

1 entry; 2 kiểm a; chỉ khi a đúng mới tới 3 kiểm b; 4 gán allow; 5 gán deny; 6 trả kết quả. N = 6, E = 7, CC = 3. Ba đường khả thi ứng với a=False, (a=True,b=False), (a=True,b=True). `b` không được đánh giá trên đường a=False. Đây là CFG tách operand; khác abstraction chỉ một predicate tổng.
