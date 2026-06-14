from main import calculate_actual_pay


def run_tests():
    print("--- ĐANG CHẠY KIỂM THỬ TÍNH LƯƠNG ---")

  
    player1 = {"name": "Faker", "salary": 5000.0, "status": "Active"}
    result1 = calculate_actual_pay(player1)
    assert result1 == 5000.0, f"Test 1 thất bại: Mong đợi 5000.0, nhận được {result1}"
    print("Test Case 1: Tuyển thủ Active (100% lương) - OK")

    
    player2 = {"name": "Ruler", "salary": 6000.0, "status": "Benched"}
    result2 = calculate_actual_pay(player2)
    assert result2 == 3000.0, f"Test 2 thất bại: Mong đợi 3000.0, nhận được {result2}"
    print("Test Case 2: Tuyển thủ Benched (50% lương) - OK")

    print("\n=> TẤT CẢ CÁC BÀI KIỂM THỬ ĐỀU THÀNH CÔNG!")


if __name__ == "__main__":
    run_tests()
