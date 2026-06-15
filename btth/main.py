from hrm_package import attendance_book
from hrm_package.ui_display import display_records
from hrm_package.attendance_logic import clock_in, clock_out
from hrm_package.time_calc import evaluate_flex_time as evaluate_shifts

while True:
    choice = input('''=== HỆ THỐNG CHẤM CÔNG RIKKEI (FLEX-TIME) ===
1. Xem bảng chấm công ngày
2. Chấm công Vào (Clock-in)
3. Chấm công Ra (Clock-out)
4. Đánh giá vi phạm
5. Thoát chương trình 
================================================= 
Chọn chức năng (1-5): ''').strip()

    match choice:
        case '1':
            display_records(attendance_book)
        
        case '2':
            clock_in(attendance_book)
            
        case '3':
            clock_out(attendance_book)
            
        case '4':
            # Gọi hàm thông qua tên Alias đã đổi ở trên
            evaluate_shifts(attendance_book)
        
        case '5':
            print('Thoát chương trình. Hệ thống đang đóng')
            break

        case _:
            print('Lựa chọn không hợp lệ, vui lòng nhập lại từ 1 đến 5.')