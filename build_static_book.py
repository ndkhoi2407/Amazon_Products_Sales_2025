
# -*- coding: utf-8 -*-
"""Tạo các notebook nguồn cho MyST từ notebooks/.

Chỉ ghi 8 file .ipynb vào book_src/; không build website,
không sửa index.md, _toc.yml, dữ liệu CSV, PDF hoặc slides.

Chạy tại thư mục dự án:
    py -3.13 build_static_book.py --book-src-only
"""

from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
SOURCE_DIR = ROOT / "notebooks"
BOOK_DIR = ROOT / "book_src"

# Có 7 notebook gốc; Q1–Q2 dùng chung một notebook.
PAGES: dict[str, str] = {
    "exploration": "01_team_data_exploration.ipynb",
    "preprocessing": "01_member2_preprocessing.ipynb",
    "member1_q1": "02_member1_q1_q2.ipynb",
    "member1_q2": "02_member1_q1_q2.ipynb",
    "member2_q3": "02_member2_q3_delivery.ipynb",
    "member2_q4": "02_member2_q4_sustainability.ipynb",
    "member3_q5": "02_member3_q5_duplicates.ipynb",
    "member3_q6": "03_member3_q6_ml.ipynb",
}

# Tên trang xuất hiện trong MyST Book Theme.
HEADINGS: dict[str, str] = {
    "exploration": "Khám phá dữ liệu (EDA)",
    "preprocessing": "Tiền xử lý và chuẩn hóa dữ liệu chung",
    "member1_q1": "Q1 – Giá bán bị khuyết",
    "member1_q2": "Q2 – Nhóm đuôi giá",
    "member2_q3": "Q3 – Ngày giao hàng dự kiến",
    "member2_q4": "Q4 – Nhãn môi trường",
    "member3_q5": "Q5 – Bản ghi lặp",
    "member3_q6": "Q6 – Dự đoán sản phẩm có coupon",
}

OWNERS: dict[str, str] = {
    "member1_q1": "Tôn Thất Việt Khoa – MSSV: 24127190",
    "member1_q2": "Tôn Thất Việt Khoa – MSSV: 24127190",
    "member2_q3": "Thiều Quang – MSSV: 24127114",
    "member2_q4": "Thiều Quang – MSSV: 24127114",
    "member3_q5": "Nguyễn Đăng Khôi – MSSV: 24127065",
    "member3_q6": "Nguyễn Đăng Khôi – MSSV: 24127065",
}

# Dịch một số tiêu đề cũ; giữ nguyên nội dung phân tích.
TRANSLATIONS: dict[str, str] = {
    "Q1: Is the published cleaned-price missingness associated with category/day?":
        "Q1: Giá bán bị khuyết có liên quan đến danh mục hoặc ngày thu thập không?",
    "Q2: Do cents-ending patterns differ by category after considering price tier?":
        "Q2: Các đuôi giá khác nhau thế nào theo danh mục và nhóm giá?",
    "Q3: Delivery lead times and within-category/date price terciles":
        "Q3: So sánh ngày giao dự kiến giữa các nhóm giá cùng danh mục và ngày thu thập",
    "Q4: Broad label counts versus strict environmental text":
        "Q4: So sánh tất cả nhãn với các nhãn liên quan đến môi trường",
    "Q5: Effect of repeated product captures on descriptive market statistics":
        "Q5: Ảnh hưởng của bản ghi sản phẩm lặp đến thống kê mô tả",
    "Q6: Predict coupon presence from pre-coupon listing attributes":
        "Q6: Dự đoán sản phẩm có coupon từ các thuộc tính quan sát được",
}


def cell_text(cell: dict[str, Any]) -> str:
    """Chuyển nội dung ô Markdown/code về kiểu chuỗi."""
    source: Any = cell.get("source", "")
    if isinstance(source, list):
        return "".join(str(part) for part in source)
    return source if isinstance(source, str) else str(source)


def translate_text(text: str) -> str:
    for original, translated in TRANSLATIONS.items():
        text = text.replace(original, translated)
    return text


def set_first_heading(
    cells: list[dict[str, Any]],
    page: str
) -> None:
    """Đổi tiêu đề H1, giữ nội dung còn lại của notebook."""
    title = "# " + HEADINGS[page]

    if page in OWNERS:
        title += "\n\n**Người thực hiện:** " + OWNERS[page]

    for cell in cells:
        if cell.get("cell_type") != "markdown":
            continue

        body = cell_text(cell)
        lines = body.splitlines()

        if lines and lines[0].startswith("# "):
            rest = "\n".join(lines[1:]).lstrip("\n")
            cell["source"] = title + (
                "\n\n" + rest if rest else ""
            )
        else:
            cell["source"] = title + "\n\n" + body

        return

    cells.insert(
        0,
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": title,
        }
    )


def make_page(page: str) -> dict[str, Any]:
    input_path = SOURCE_DIR / PAGES[page]

    if not input_path.is_file():
        raise FileNotFoundError(
            f"Không tìm thấy notebook gốc: {input_path}"
        )

    notebook: dict[str, Any] = json.loads(
        input_path.read_text(encoding="utf-8-sig")
    )

    cells: list[dict[str, Any]] = copy.deepcopy(
        notebook["cells"]
    )

    # Notebook Q1 và Q2 nằm trong cùng một file gốc.
    if page == "member1_q1":
        cells = cells[:6]

    elif page == "member1_q2":
        cells = cells[6:]

        if not cells:
            raise ValueError(
                "Notebook Q1/Q2 không có các ô của Q2"
            )

    # Chuyển các tiêu đề cũ sang tiếng Việt.
    for cell in cells:
        if cell.get("cell_type") == "markdown":
            cell["source"] = translate_text(
                cell_text(cell)
            )

    # Q2 cần một tiêu đề H1 riêng.
    if page == "member1_q2":
        cells.insert(
            0,
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": (
                    "# " + HEADINGS[page]
                    + "\n\n**Người thực hiện:** "
                    + OWNERS[page]
                ),
            }
        )
    else:
        set_first_heading(cells, page)

    # Bổ sung id cho các ô nếu notebook cũ chưa có.
    for index, cell in enumerate(cells, 1):
        cell.setdefault(
            "id",
            f"{page}-{index:03d}"
        )

    notebook["cells"] = cells
    return notebook


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Tạo nguồn MyST từ 7 notebook gốc"
    )

    parser.add_argument(
        "--book-src-only",
        action="store_true",
        help="Chỉ tạo 8 notebook trong book_src/"
    )

    args = parser.parse_args()

    if not args.book_src_only:
        parser.error(
            "Hãy chạy với --book-src-only để không "
            "ghi đè trang Jupyter Book đã chỉnh."
        )

    BOOK_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    for page in PAGES:
        result = make_page(page)
        target = BOOK_DIR / f"{page}.ipynb"

        target.write_text(
            json.dumps(
                result,
                ensure_ascii=False,
                indent=1
            ) + "\n",
            encoding="utf-8"
        )

        print(
            f"OK: {target.relative_to(ROOT)} "
            f"({len(result['cells'])} ô)"
        )

    print(
        "\nĐã tạo đủ 8 notebook nguồn. "
        "index.md và myst.yml giữ nguyên."
    )

    print("Build MyST: cd book_src; ..\\.venv313\\Scripts\\myst.exe build --html")


if __name__ == "__main__":
    main()
