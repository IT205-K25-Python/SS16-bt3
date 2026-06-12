def validate_gender(gender_input):
    normalized_gender = gender_input.strip().lower()
    return normalized_gender in ["nam", "nu"]

def find_patient_index(patient_list, patient_id):
    target_id = patient_id.strip().upper()
    for i in range(len(patient_list)):
        if patient_list[i][0] == target_id:
            return i
    return -1

def display_patients(patient_list):
    print("\n----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    if not patient_list:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return
    
    for i, p in enumerate(patient_list, 1):
        print(f"{i}. Mã: {p[0]} | Tên: {p[1]} | Giới tính: {p[2]} | Bệnh: {p[3]}")

def add_patient(patient_list):
    print("\n----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    
    p_id = input("Nhập mã bệnh nhân: ").strip().upper()
    if not p_id:
        print("Mã bệnh nhân không được để trống!")
        return
    if find_patient_index(patient_list, p_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    p_name = input("Nhập tên bệnh nhân: ").strip().title()
    if not p_name:
        print("Tên bệnh nhân không được để trống!")
        return

    while True:
        p_gender_raw = input("Nhập giới tính Nam/Nu: ")
        if validate_gender(p_gender_raw):
            p_gender = p_gender_raw.strip().title() # Chuẩn hóa thành 'Nam' hoặc 'Nu'
            break
        print("\nGiới tính không hợp lệ, vui lòng nhập lại!")

    p_diag = input("Nhập chẩn đoán bệnh: ").strip().capitalize()
    if not p_diag:
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient_list.append([p_id, p_name, p_gender, p_diag])
    print("\nTiếp nhận bệnh nhân thành công!")

def update_diagnosis(patient_list):
    print("\n----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    p_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    if not p_id:
        print("Mã bệnh nhân không được để trống!")
        return

    idx = find_patient_index(patient_list, p_id)
    if idx == -1:
        print(f"Không tìm thấy hồ sơ mang mã {p_id}!")
        return

    patient = patient_list[idx]
    print(f"Tìm thấy bệnh nhân: {patient[1]}")
    print(f"Chẩn đoán hiện tại: {patient[3]}")

    new_diag = input("Nhập chẩn đoán mới: ").strip().capitalize()
    if not new_diag:
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient_list[idx][3] = new_diag
    print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease(patient_list):
    print("\n----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    keyword = input("Nhập từ khóa tên bệnh: ").strip()
    
    if not keyword:
        print("\nTừ khóa tìm kiếm không được để trống!")
        return

    keyword_lower = keyword.lower()
    results = []

    for p in patient_list:
        if keyword_lower in p[3].lower():
            results.append(p)

    if not results:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
    else:
        print("\nKết quả tìm kiếm:")
        for i, p in enumerate(results, 1):
            print(f"{i}. Mã: {p[0]} | Tên: {p[1]} | Giới tính: {p[2]} | Bệnh: {p[3]}")

    print(f"\nCó tổng cộng {len(results)} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")

def main():
    patients = [
        ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
        ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
    ]

    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
        print("1. Hiển thị danh sách bệnh nhân")
        print("2. Tiếp nhận bệnh nhân mới")
        print("3. Cập nhật chẩn đoán bệnh theo mã BN")
        print("4. Tìm kiếm và thống kê theo tên bệnh")
        print("5. Thoát chương trình")
        print("===========================================")
        
        choice = input("Nhập lựa chọn của bạn: ").strip()
        
        match choice:
            case '1':
                display_patients(patients)
            case '2':
                add_patient(patients)
            case '3':
                update_diagnosis(patients)
            case '4':
                search_by_disease(patients)
            case '5':
                print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                break
            case _: 
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

if __name__ == "__main__":
    main()