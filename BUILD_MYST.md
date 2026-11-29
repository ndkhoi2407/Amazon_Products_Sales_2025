# Hướng dẫn build báo cáo MyST (Windows, Python 3.13 không dùng .venv)

## 1. Giới thiệu

Nguồn MyST nằm ở `book_src/`, cấu hình tại `book_src/myst.yml`. Báo cáo gồm 13 trang: giới thiệu, nguồn, EDA, tiền xử lý, Q1–Q6, phương pháp, giá trị thực tế và tổng kết.

## 2. Cài đặt

Mở PowerShell tại thư mục gốc `D:\Amazon_CSC17104_NHOM19` (hoặc thư mục gốc tương ứng nếu chuyển project):

```powershell
py -3.13 --version
py -3.13 -m pip install -r .\requirements.txt
py -3.13 -m pip install mystmd
```

Các lệnh trên chạy bằng Python hệ thống, không tạo môi trường ảo. Nếu Windows Application Control chặn `myst.exe`, sử dụng cách gọi qua `mystmd_py.main` bên dưới.

## 3. Build HTML

```powershell
Set-Location .\book_src
py -3.13 -c "import sys; from mystmd_py.main import main; sys.argv=['myst','build','--html']; sys.exit(main())"
Test-Path .\_build\html\index.html
```

Kết quả `True` cho biết file HTML trang chủ đã được tạo. MyST dùng server để hiển thị, không mở file HTML bằng giao thức `file://` vì tài nguyên động có thể không tải đúng.

## 4. Chạy website tại cổng 3000

Tại thư mục `book_src/`:

```powershell
py -3.13 -c "import sys; from mystmd_py.main import main; sys.argv=['myst','start','--port','3000']; sys.exit(main())"
```

Mở `http://localhost:3000` khi Terminal thông báo ứng dụng chạy. Dòng `Content server started on port 3100` là máy chủ nội dung phụ, không có nghĩa website phải dùng cổng 3100.

Nếu 3000 đã bị chương trình khác chiếm, kiểm tra bằng:

```powershell
Get-NetTCPConnection -LocalPort 3000 -State Listen -ErrorAction SilentlyContinue
```

Giữ Terminal hoạt động lúc xem website; nhấn `Ctrl + C` khi muốn dừng.

## 5. Kiểm thử và tái tạo kết quả

Trở về thư mục gốc:

```powershell
Set-Location ..
py -3.13 -m pytest -q
py -3.13 -m src.run_all
```

Bộ test trong bản kiểm tra gần nhất có 16 bài, tất cả đạt. Kiểm tra `outputs/tables/q6_results.json` để xác minh mô hình được CV chọn; với scikit-learn 1.8.0 là RandomForest.

## 6. Cấu trúc báo cáo

- `book_src/myst.yml`: cấu hình MyST.
- `book_src/index.md`, `dataset.md`, `methodology.md`, `decision.md`, `summary.md`: nội dung Markdown.
- `book_src/*.ipynb`: notebook nguồn MyST, bao gồm Q1–Q6.
- `notebooks/`: notebook phân tích; `src/`: mã xử lý; `data/`: dữ liệu; `outputs/`: kết quả và biểu đồ.
- `LLM_USAGE.md`: nhật ký sử dụng công cụ AI.

**Chú ý:** `build_static_book.py` có thể ghi đè notebook nguồn. Không chạy nếu đã chỉnh trực tiếp nội dung ở `book_src/` mà chưa sao lưu/đồng bộ. Build MyST không thay thế kiểm tra kết quả phân tích.
