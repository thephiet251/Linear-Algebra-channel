# Giải bài tập đại số tuyến tính bằng hình động

Mã nguồn các video của kênh. Mỗi video giải trọn một bài tập, vừa tính vừa cho thấy phép tính đó làm gì trên hình.

![Đường thẳng xoay quanh nghiệm khi khử Gauss](docs/bai01.gif)

## Các bài

| Bài | Nội dung | Mã nguồn | Thông tin đăng YouTube |
|---|---|---|---|
| 1 | Giải hệ hai phương trình bằng khử Gauss | [bai01.py](bai01/bai01.py) | [youtube.md](bai01/youtube.md) |

## Dựng video

Cần Python 3.11 trở lên, [Manim](https://docs.manim.community/en/stable/installation.html) và LaTeX.

```bash
pip install -r requirements.txt

# Tải giọng đọc tiếng Việt (khoảng 64 MB)
curl -L https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-vi_VN-vais1000-medium.tar.bz2 | tar xj -C assets

manim -qh --fps 30 bai01/bai01.py Bai01         # video và phụ đề .srt
manim -s -r 1280,720 bai01/bai01.py Bia01       # ảnh bìa
```

Chạy lần lượt từng lệnh `manim`: hai lệnh chạy cùng lúc sẽ xoá nhầm file tạm của nhau.

Kết quả nằm trong `media/`. Khi xem thử, thay `-qh --fps 30` bằng `-ql` cho nhanh.

## Thêm bài mới

Tạo `baiNN/baiNN.py` với một lớp kế thừa `BaiGiai` trong [chung/khung.py](chung/khung.py). Hình vẽ trong khối `with self.giang("lời giảng")` chạy cùng lúc với giọng đọc. Nếu câu có ký hiệu, truyền thêm lời đọc viết bằng chữ, ví dụ `x + 2y` đọc là "ích cộng hai i".

## Ghi công

- Giọng đọc: huấn luyện từ bộ dữ liệu [VAIS-1000](https://ieee-dataport.org/documents/vais-1000-vietnamese-speech-synthesis-corpus), giấy phép CC BY 4.0
- Font chữ: Be Vietnam Pro, giấy phép [OFL](assets/fonts/OFL.txt)
