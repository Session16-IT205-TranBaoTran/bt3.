I. Tài liệu Phân tích và Thiết kế Giải pháp
1. Phân tích Input/Output của các hàm nghiệp vụ
Hàm display_patients

Input: patient_list (List chứa các list con, mỗi list con gồm 4 thông tin của bệnh nhân).

Output: None (Chỉ in danh sách ra màn hình terminal).

Hàm validate_gender (Helper Function)

Input: gender_input (Chuỗi giới tính do người dùng nhập thô).

Output: True nếu chuỗi sau chuẩn hóa là "nam" hoặc "nu", ngược lại trả về False.

Hàm add_patient

Input: patient_list (List danh sách tổng của các bệnh nhân).

Output: None (Hàm sửa đổi trực tiếp trên list truyền vào thông qua tham chiếu).

Hàm find_patient_index (Helper Function)

Input: patient_list (List danh sách tổng), patient_id (Chuỗi mã bệnh nhân cần tìm).

Output: int (Vị trí chỉ số index của bệnh nhân trong list lớn, hoặc -1 nếu không tồn tại).

Hàm update_diagnosis

Input: patient_list (List danh sách tổng của các bệnh nhân).

Output: None (Hàm cập nhật trực tiếp chuỗi chẩn đoán của bệnh nhân tại index tìm được).

Hàm search_by_disease

Input: patient_list (List danh sách tổng của các bệnh nhân).

Output: None (In danh sách kết quả lọc và số lượng thống kê ra màn hình).

2. Đề xuất giải pháp & Cơ chế tương tác dữ liệu
Tương tác giữa String và List: Trong bài toán này, cấu trúc dữ liệu tổng là một List đa chiều (List lồng List). Mỗi phần tử bên trong List lớn lại là một List con chứa các String đại diện cho các thuộc tính riêng biệt (Mã, Tên, Giới tính, Bệnh). Do String có tính chất bất biến (Immutable), các hàm xử lý chuỗi (.strip(), .upper(), .title(), .capitalize()) sẽ tạo ra các giá trị chuỗi mới đã được làm sạch, sau đó các chuỗi mới này mới được đóng gói vào List con để lưu trữ.

Cơ chế truyền tham số: Khi truyền patient_list vào các hàm, Python sử dụng cơ chế truyền tham chiếu đối tượng (Pass-by-object-reference). Vì List là một đối tượng có thể thay đổi (Mutable), nên khi ta thực hiện các thao tác chỉnh sửa dữ liệu như .append() hoặc gán đè phần tử bên trong hàm, các thay đổi đó sẽ trực tiếp tác động lên vùng nhớ gốc của danh sách patients ở luồng chạy chính mà không cần phải dùng lệnh return để trả về danh sách mới.

II. Triển khai mã nguồn (Source Code)
Python
patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def find_patient_index(patient_list, patient_id):
    cleaned_id = patient_id.strip().upper()
    for i in range(len(patient_list)):
        if patient_list[i][0] == cleaned_id:
            return i
    return -1

def validate_gender(gender_input):
    cleaned_gender = gender_input.strip().lower()
    if cleaned_gender in ["nam", "nu"]:
        return True
    return False

def display_patients(patient_list):
    if not patient_list:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return
    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    for idx, p in enumerate(patient_list, 1):
        print(f"{idx}. Mã: {p[0]} | Tên: {p[1]:<13} | Giới tính: {p[2]:<3} | Bệnh: {p[3]}")

def add_patient(patient_list):
    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    
    raw_id = input("Nhập mã bệnh nhân: ")
    if not raw_id.strip():
        print("Mã bệnh nhân không được để trống!")
        return
        
    if find_patient_index(patient_list, raw_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return
        
    raw_name = input("Nhập tên bệnh nhân: ")
    if not raw_name.strip():
        print("Tên bệnh nhân không được để trống!")
        return
        
    raw_gender = input("Nhập giới tính Nam/Nu: ")
    while not validate_gender(raw_gender):
        print("\nGiới tính không hợp lệ, vui lòng nhập lại!")
        raw_gender = input("Nhập giới tính Nam/Nu: ")
        
    raw_diagnosis = input("Nhập chẩn đoán bệnh: ")
    if not raw_diagnosis.strip():
        print("Chẩn đoán bệnh không được để trống!")
        return

    final_id = raw_id.strip().upper()
    final_name = raw_name.strip().title()
    final_gender = raw_gender.strip().lower().capitalize()
    final_diagnosis = raw_diagnosis.strip().capitalize()
    
    patient_list.append([final_id, final_name, final_gender, final_diagnosis])
    print("\nTiếp nhận bệnh nhân thành công!")
    print("Sau khi chuẩn hóa, dữ liệu được lưu vào danh sách là:")
    print(f"['{final_id}', '{final_name}', '{final_gender}', '{final_diagnosis}']")

def update_diagnosis(patient_list):
    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    raw_id = input("Nhập mã bệnh nhân cần cập nhật: ")
    
    if not raw_id.strip():
        print("Mã bệnh nhân không được để trống!")
        return
        
    index = find_patient_index(patient_list, raw_id)
    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {raw_id.strip().upper()}!")
        return
        
    print(f"Tìm thấy bệnh nhân: {patient_list[index][1]}")
    print(f"Chẩn đoán hiện tại: {patient_list[index][3]}")
    
    raw_diagnosis = input("Nhập chẩn đoán mới: ")
    if not raw_diagnosis.strip():
        print("Chẩn đoán bệnh không được để trống!")
        return
        
    patient_list[index][3] = raw_diagnosis.strip().capitalize()
    print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease(patient_list):
    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    keyword = input("Nhập từ khóa tên bệnh: ").strip()
    
    if not keyword:
        print("\nTừ khóa tìm kiếm không được để trống!")
        return
        
    count = 0
    match_patients = []
    
    for p in patient_list:
        if keyword.lower() in p[3].lower():
            match_patients.append(p)
            
    if match_patients:
        print("Kết quả tìm kiếm:")
        for idx, p in enumerate(match_patients, 1):
            print(f"{idx}. Mã: {p[0]} | Tên: {p[1]:<13} | Giới tính: {p[2]:<3} | Bệnh: {p[3]}")
    else:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
        
    print(f"\nCó tổng cộng {len(match_patients)} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")

def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
        print("1. Hiển thị danh sách bệnh nhân")
        print("2. Tiếp nhận bệnh nhân mới")
        print("3. Cập nhật chẩn đoán bệnh theo mã BN")
        print("4. Tìm kiếm và thống kê theo tên bệnh")
        print("5. Thoát chương trình")
        print("=============================================")
        
        choice = input("Nhập lựa chọn của bạn: ").strip()
        print()
        
        if choice == "1":
            display_patients(patients)
        elif choice == "2":
            add_patient(patients)
        elif choice == "3":
            update_diagnosis(patients)
        elif choice == "4":
            search_by_disease(patients)
        elif choice == "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

main()



































