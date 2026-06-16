from data import flights

from core.logistics import display_flights
from core.manager import add_flight

from utils.time_helper import calculate_eta
from utils.file_helper import create_log_folder


def display_menu():
    print("\n===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====")
    print("1. Hiển thị lịch trình và Thống kê hậu cần")
    print("2. Tiếp nhận chuyến bay mới")
    print("3. Tính thời gian hạ cánh dự kiến (ETA)")
    print("4. Khởi tạo thư mục lưu trữ log hệ thống")
    print("5. Thoát chương trình")
    print("==================================================")


while True:
    display_menu()

    try:
        choice = int(input("Nhập lựa chọn của bạn: "))

        match choice:
            case 1:
                display_flights(flights)

            case 2:
                add_flight(flights)

            case 3:
                calculate_eta(flights)

            case 4:
                create_log_folder()

            case 5:
                print("Cảm ơn kỹ sư đã sử dụng hệ thống!")
                break

            case _:
                print("Vui lòng nhập từ 1 đến 5!")

    except ValueError:
        print(
            "Lựa chọn không hợp lệ! "
            "Vui lòng nhập số từ 1 đến 5."
        )