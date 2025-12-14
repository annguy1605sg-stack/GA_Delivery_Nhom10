"""Bộ dữ liệu dựa trên thời gian di chuyển ước lượng gần với thực tế
cho bài toán giao hàng xuất phát từ ĐH Công nghiệp Hà Nội.

KHÔNG sử dụng số ngẫu nhiên.

- Node 0: ĐH Công nghiệp Hà Nội (Bắc Từ Liêm, Hà Nội) ở tất cả các bộ.
- Các node còn lại là quận nội thành Hà Nội hoặc các tỉnh/thành miền Bắc.

TIME_*: thời gian di chuyển ước lượng (phút) bằng ô tô, đối xứng.
COST_*: chi phí ước lượng (VND), tính từ TIME_* với đơn giá/phút cố định:
    - SMALL:  2.000 VND/phút (nội thành)
    - MEDIUM: 2.500 VND/phút (liên tỉnh gần)
    - LARGE:  3.000 VND/phút (đường dài)
"""
from __future__ import annotations

from typing import List


# ==========================
# Thông tin địa điểm
# ==========================

LOCATIONS_SMALL: List[str] = [
    "0 - ĐH Công nghiệp Hà Nội (Bắc Từ Liêm)",
    "1 - Quận Cầu Giấy",
    "2 - Quận Ba Đình",
    "3 - Quận Hoàn Kiếm",
    "4 - Quận Hai Bà Trưng",
    "5 - Quận Thanh Xuân",
]

LOCATIONS_MEDIUM: List[str] = [
    "0 - ĐH Công nghiệp Hà Nội (Bắc Từ Liêm)",
    "1 - Quận Hoàn Kiếm (Trung tâm Hà Nội)",
    "2 - Hải Phòng",
    "3 - Hạ Long (Quảng Ninh)",
    "4 - Hải Dương",
    "5 - Bắc Ninh",
    "6 - Thái Nguyên",
    "7 - Ninh Bình",
    "8 - Nam Định",
]

LOCATIONS_LARGE: List[str] = [
    "0 - ĐH Công nghiệp Hà Nội (Bắc Từ Liêm)",
    "1 - Quận Hoàn Kiếm (Hà Nội)",
    "2 - Hải Phòng",
    "3 - Hạ Long (Quảng Ninh)",
    "4 - Hải Dương",
    "5 - Bắc Ninh",
    "6 - Thái Nguyên",
    "7 - Ninh Bình",
    "8 - Nam Định",
    "9 - Thanh Hóa",
    "10 - Vinh (Nghệ An)",
    "11 - Lạng Sơn",
    "12 - Lào Cai (Sa Pa)",
]


# ==========================
# Bộ dữ liệu SMALL – nội thành Hà Nội
# ==========================

TIME_SMALL: List[List[float]] = [
    #  0   1   2   3   4   5
    [0.0, 20, 25, 30, 35, 25],  # 0 - HaUI
    [20,  0.0, 15, 20, 25, 15], # 1 - Cầu Giấy
    [25,  15, 0.0, 10, 20, 20], # 2 - Ba Đình
    [30,  20, 10, 0.0, 15, 25], # 3 - Hoàn Kiếm
    [35,  25, 20, 15, 0.0, 20], # 4 - Hai Bà Trưng
    [25,  15, 20, 25, 20, 0.0], # 5 - Thanh Xuân
]


# ==========================
# Bộ dữ liệu MEDIUM – Hà Nội và các tỉnh miền Bắc lân cận
# ==========================

TIME_MEDIUM: List[List[float]] = [
    #  0    1    2    3    4    5    6    7    8
    [0.0,  30,  120, 150, 90,  60,  90,  120, 150],  # 0 - HaUI
    [30,   0.0, 105, 150, 80,  45,  90,  120, 135],  # 1 - Hoàn Kiếm
    [120,  105, 0.0, 90,  60,  100, 150, 180, 150],  # 2 - Hải Phòng
    [150,  150, 90,  0.0, 90,  120, 180, 210, 210],  # 3 - Hạ Long
    [90,   80,  60,  90,  0.0, 60,  120, 150, 140],  # 4 - Hải Dương
    [60,   45,  100, 120, 60,  0.0, 90,  130, 140],  # 5 - Bắc Ninh
    [90,   90,  150, 180, 120, 90,  0.0, 180, 195],  # 6 - Thái Nguyên
    [120,  120, 180, 210, 150, 130, 180, 0.0, 60],   # 7 - Ninh Bình
    [150,  135, 150, 210, 140, 140, 195, 60,  0.0],  # 8 - Nam Định
]


# ==========================
# Bộ dữ liệu LARGE – mở rộng miền Bắc
# ==========================

TIME_LARGE: List[List[float]] = [
    #   0    1    2    3    4    5    6    7    8    9    10   11   12
    [ 0.0,  30,  120, 150, 90,  60,  90,  120, 150, 210, 300, 180, 300],  # 0  HaUI
    [ 30,  0.0, 105, 150, 80,  45,  90,  120, 135, 200, 290, 170, 290],   # 1  Hoàn Kiếm
    [120, 105,  0.0, 90,  60, 100, 150, 180, 150, 240, 330, 210, 330],    # 2  Hải Phòng
    [150, 150,  90,  0.0, 90, 120, 180, 210, 210, 270, 360, 240, 360],    # 3  Hạ Long
    [ 90,  80,  60,  90,  0.0, 60, 120, 150, 140, 210, 300, 190, 310],    # 4  Hải Dương
    [ 60,  45, 100, 120, 60,  0.0, 90, 130, 140, 200, 290, 170, 300],     # 5  Bắc Ninh
    [ 90,  90, 150, 180,120,  90,  0.0,180, 195, 240, 330, 150, 360],     # 6  Thái Nguyên
    [120, 120, 180, 210,150, 130, 180, 0.0, 60,  90, 180, 240, 300],      # 7  Ninh Bình
    [150, 135, 150, 210,140, 140, 195, 60,  0.0,120, 210, 250, 310],      # 8  Nam Định
    [210, 200, 240, 270,210, 200, 240, 90, 120, 0.0,150, 300, 360],       # 9  Thanh Hóa
    [300, 290, 330, 360,300, 290, 330,180, 210,150, 0.0,360, 420],        # 10 Vinh
    [180, 170, 210, 240,190, 170, 150,240, 250,300, 360, 0.0,420],        # 11 Lạng Sơn
    [300, 290, 330, 360,310, 300, 360,300, 310,360, 420, 420, 0.0],       # 12 Lào Cai (Sa Pa)
]


# ==========================
# Hàm sinh ma trận COST từ TIME
# ==========================

def _time_to_cost_matrix(time_matrix: List[List[float]], cost_per_min: float) -> List[List[float]]:
    n = len(time_matrix)
    cost = [[0.0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j:
                cost[i][j] = 0.0
            else:
                cost[i][j] = round(float(time_matrix[i][j]) * cost_per_min, 1)
    return cost


# Tạo COST_* dựa trên TIME_* với đơn giá cố định
COST_SMALL: List[List[float]] = _time_to_cost_matrix(TIME_SMALL, cost_per_min=2000.0)
COST_MEDIUM: List[List[float]] = _time_to_cost_matrix(TIME_MEDIUM, cost_per_min=2500.0)
COST_LARGE: List[List[float]] = _time_to_cost_matrix(TIME_LARGE, cost_per_min=3000.0)
