atm_vault_balance = 50000000   # 50 triệu
user_account_balance = 10000000  # 10 triệu

def display_balances():
    """
    Hiển thị số dư tài khoản và số tiền mặt trong ATM (debug).
    Không nhận tham số, không trả về giá trị.
    """
    print("--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")

def deposit_money(amount):
    """
    Nạp tiền vào tài khoản và ATM.
    Tham số:
        amount (int): số tiền muốn nạp.
    Giá trị trả về:
        True nếu nạp thành công, False nếu dữ liệu không hợp lệ.
    """
    global atm_vault_balance, user_account_balance
    if amount <= 0:
        print("Số tiền không hợp lệ.")
        return False
    user_account_balance += amount
    atm_vault_balance += amount
    print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND.")
    return True

def check_withdrawal_rules(amount):
    """
    Kiểm tra điều kiện rút tiền.
    Tham số:
        amount (int): số tiền khách muốn rút.
    Giá trị trả về:
        "INSUFFICIENT_FUNDS" nếu tài khoản không đủ.
        "ATM_OUT_OF_CASH" nếu ATM không đủ tiền mặt.
        "INVALID_AMOUNT" nếu số tiền không hợp lệ hoặc không phải bội số của 50,000.
        "OK" nếu hợp lệ.
    """
    fee = 1100
    total_deduction = amount + fee

    if amount <= 0:
        return "INVALID_AMOUNT"
    if amount % 50000 != 0:
        return "INVALID_AMOUNT"
    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"
    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
    return "OK"

def execute_withdrawal(total_deduction, amount_to_dispense):
    """
    Thực hiện rút tiền: trừ tài khoản và ATM.
    Tham số:
        total_deduction (int): tổng số tiền bị trừ (bao gồm phí).
        amount_to_dispense (int): số tiền mặt khách nhận.
    Giá trị trả về:
        None. Hàm cập nhật trực tiếp biến toàn cục.
    """
    global atm_vault_balance, user_account_balance
    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense
    print("Giao dịch đang xử lý...")
    print("Phí giao dịch: 1,100 VND")
    print(f"Bạn đã rút thành công {amount_to_dispense:,} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")

def main():
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Kết thúc giao dịch")
        print("=====================================")

        choice = input("Vui lòng chọn giao dịch (1-4): ")

        try:
            choice = int(choice)
        except ValueError:
            print("Lỗi: Vui lòng nhập số từ 1 đến 4.")
            continue

        if choice == 1:
            display_balances()
        elif choice == 2:
            try:
                amount = int(input("--- NẠP TIỀN ---\nNhập số tiền muốn nạp: "))
                deposit_money(amount)
            except ValueError:
                print("Lỗi: Vui lòng nhập số hợp lệ.")
        elif choice == 3:
            try:
                amount = int(input("--- RÚT TIỀN ---\nNhập số tiền cần rút: "))
                status = check_withdrawal_rules(amount)
                if status == "INVALID_AMOUNT":
                    print("Số tiền rút phải là bội số của 50,000 và lớn hơn 0.")
                elif status == "INSUFFICIENT_FUNDS":
                    print("Giao dịch thất bại: Tài khoản không đủ tiền.")
                elif status == "ATM_OUT_OF_CASH":
                    print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
                elif status == "OK":
                    fee = 1100
                    total_deduction = amount + fee
                    execute_withdrawal(total_deduction, amount)
            except ValueError:
                print("Lỗi: Vui lòng nhập số hợp lệ.")
        elif choice == 4:
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            break
        else:
            print("Lỗi: Vui lòng chọn số từ 1 đến 4.")

# Chạy chương trình
if __name__ == "__main__":
    main()
