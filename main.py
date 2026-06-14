import logging

logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

roster = [
    {"player_id": "P01", "name": "Faker", "role": "Mid Lane", "salary": 5000.0, "status": "Active"},
    {"player_id": "P02", "name": "Oner", "role": "Jungle", "salary": 3500.0, "status": "Active"},
    {"player_id": "P03", "name": "Ruler", "role": "ADC", "salary": 6000.0, "status": "Benched"},
]

def calculate_actual_pay(player):
    """Tính lương thực nhận: Active = 100%, Benched = 50%."""
    salary = player.get("salary", 0)
    return salary if player.get("status") == "Active" else salary * 0.5

def display_roster():
    logging.info("Coach viewed the team roster.")
    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<10} | {'Trạng thái'}")
    print("-" * 75)
    if not roster:
        print("Đội hình hiện đang trống.")
        return
    for p in roster:
        name_display = f"{p['name']} {'[DỰ BỊ]' if p['status'] == 'Benched' else ''}"
        print(f"{p['player_id']:<8} | {name_display:<20} | {p['role']:<15} | {p['salary']:<10.1f} | {p['status']}")

def sign_player():
    pid = input("Nhập mã tuyển thủ: ").strip().upper()
    if any(p["player_id"] == pid for p in roster):
        print("Lỗi: Mã đã tồn tại!")
        logging.warning(f"Failed to sign player - Duplicate player ID {pid}")
        return
    try:
        name = input("Nhập tên: ")
        role = input("Nhập vị trí: ")
        salary = float(input("Nhập mức lương: "))
        if salary <= 0: raise ValueError
        roster.append({"player_id": pid, "name": name, "role": role, "salary": salary, "status": "Active"})
        logging.info(f"Signed new player {name} with salary {salary}")
        print("Thêm thành công!")
    except ValueError:
        print("Lỗi: Lương phải là số dương!")
        logging.warning("Failed to sign player - Invalid salary input")

def update_player_status():
    pid = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()
    player = next((p for p in roster if p["player_id"] == pid), None)
    if not player:
        print("Không tìm thấy tuyển thủ!")
        logging.warning(f"Failed to update player - Player ID {pid} not found")
        return
    
    print(f"Tuyển thủ: {player['name']} | Trạng thái: {player['status']}")
    choice = input("Bạn muốn (1) Cập nhật lương hay (2) Cập nhật trạng thái? ")
    if choice == "1":
        new_salary = float(input("Nhập lương mới: "))
        player["salary"] = new_salary
        logging.info(f"Updated player {pid} salary to {new_salary}")
    elif choice == "2":
        player["status"] = "Benched" if player["status"] == "Active" else "Active"
        logging.info(f"Updated player {pid} status to {player['status']}")

def generate_payroll_report():
    print("\n--- BÁO CÁO QUỸ LƯƠNG ---")
    total = 0
    try:
        for p in roster:
            actual = calculate_actual_pay(p)
            total += actual
            print(f"{p['player_id']} | {p['name']:<10} | {p['status']:<8} | Gốc: {p['salary']:<7.1f} | Nhận: {actual:.1f}")
        print(f"Tổng quỹ lương: {total:.1f}")
        logging.info(f"Generated monthly payroll report. Total: {total}")
    except KeyError as e:
        print("Lỗi: Dữ liệu bị thiếu!")
        logging.error(f"Missing key while generating payroll report: {e}")

# Main loop
while True:
    print("\n====== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
    print("1. Xem đội hình | 2. Chiêu mộ | 3. Cập nhật | 4. Báo cáo | 5. Thoát")
    choice = input("Chọn (1-5): ")
    if choice == "1": 
        display_roster()
    elif choice == "2":
        sign_player()
    elif choice == "3": 
        update_player_status()
    elif choice == "4":
        generate_payroll_report()
    elif choice == "5":
        print ("Kết thúc chương trình . Hẹn gặp lại bạn nhé ")
        logging.info("System shutting down.")
        break