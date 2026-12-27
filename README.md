# Giải bài tập đại số tuyến tính bằng hình động

Mã nguồn các video của kênh. Mỗi video giải trọn một bài tập, vừa tính vừa cho thấy phép tính đó làm gì trên hình.

![Đường thẳng xoay quanh nghiệm khi khử Gauss](docs/bai01.gif)

## Các bài

| Bài | Nội dung | Mã nguồn | Thông tin đăng YouTube |
|---|---|---|---|
| 1 | Giải hệ hai phương trình bằng khử Gauss, rồi cách làm nhanh | [bai01.py](bai01/bai01.py) | [youtube.md](bai01/youtube.md) |
| 2 | Hệ ba ẩn: khử theo chỉ số tăng dần, rồi tự chọn trụ để tránh phân số | [bai02.py](bai02/bai02.py) | [youtube.md](bai02/youtube.md) |

## Dựng video

Cần Python 3.11 trở lên, [Manim](https://docs.manim.community/en/stable/installation.html) và LaTeX.

```bash
pip install -r requirements.txt

# Tải giọng đọc tiếng Anh (khoảng 350 MB)
G=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
mkdir -p assets/kokoro
curl -L -o assets/kokoro/kokoro-v1.0.onnx $G/kokoro-v1.0.onnx
curl -L -o assets/kokoro/voices-v1.0.bin $G/voices-v1.0.bin

manim -qh --fps 30 bai01/bai01.py Bai01         # video
manim -s -r 1280,720 bai01/bai01.py Bia01       # ảnh bìa
```

Chạy lần lượt từng lệnh `manim`: hai lệnh chạy cùng lúc sẽ xoá nhầm file tạm của nhau.

Kết quả nằm trong `media/`, phụ đề tiếng Việt và tiếng Anh nằm trong `media/phu_de/`. Đặt `CHU=en` trước lệnh `manim` nếu muốn chữ trên hình là tiếng Anh. Khi xem thử, thay `-qh --fps 30` bằng `-ql` cho nhanh.

## Thêm bài mới

Tạo `baiNN/baiNN.py` với một lớp kế thừa `BaiGiai` trong [chung/khung.py](chung/khung.py). Hình vẽ trong khối `with self.giang(en, vi, loi)` chạy cùng lúc với giọng đọc. `en` và `vi` là phụ đề hai thứ tiếng. `loi` là lời đọc viết bằng chữ, cần khi câu có ký hiệu, ví dụ `x₁ = 2` đọc là "x one equals two".

## Ghi công

- Giọng đọc: mô hình [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M), giọng am_michael, giấy phép Apache 2.0
- Font chữ: Be Vietnam Pro, giấy phép [OFL](assets/fonts/OFL.txt)
