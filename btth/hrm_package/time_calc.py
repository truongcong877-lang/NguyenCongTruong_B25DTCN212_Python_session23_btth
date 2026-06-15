from datetime import datetime

def evaluate_flex_time(attendance_book):
    print("\n--- ĐÁNH GIÁ VI PHẠM (FLEX-TIME) ---")
    has_checked = False
    
    max_late_time = datetime.strptime("10:00", "%H:%M")
    
    for record in attendance_book:
        if record["times"][0] and record["times"][1]:
            has_checked = True
            emp_id = record["id"]
            name = record["name"]
            
            t_in = datetime.strptime(record["times"][0], "%H:%M")
            t_out = datetime.strptime(record["times"][1], "%H:%M")
            
            if t_in > max_late_time:
                print(f"❌ {emp_id} - {name} - Vi phạm: Đến muộn quá 90 phút (Sau 10:00).")
            else:
                duration_seconds = (t_out - t_in).total_seconds()
                duration_hours = duration_seconds / 3600
                
                if duration_hours < 9:
                    print(f"{emp_id} - {name} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.")
                else:
                    print(f"{emp_id} - {name} - Hợp lệ: Hoàn thành ca làm việc.")
                    
    if not has_checked:
        print("Không có nhân viên nào đủ dữ liệu (Vào & Ra) để đánh giá.")