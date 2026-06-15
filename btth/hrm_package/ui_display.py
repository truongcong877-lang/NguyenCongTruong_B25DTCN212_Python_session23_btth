from tabulate import tabulate

def display_records(atendances):
    print("\n--- BẢNG CHẤM CÔNG ---")
    
    table_data = []
    for atend in atendances:
        clock_in = atend['times'][0]
        clock_out = atend['times'][1] if atend['times'][1] else "[Đang làm việc]"
        
        table_data.append([atend['id'], atend['name'], clock_in, clock_out])

    headers = ["Mã NV", "Tên Nhân Viên", "Giờ Vào", "Giờ Ra"]
    display = tabulate(table_data, headers=headers, tablefmt="github")
    print(display)