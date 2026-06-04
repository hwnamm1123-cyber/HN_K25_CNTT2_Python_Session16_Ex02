""" 
    Phân tích lỗi !
    DÒNG LỆNH new_prescription.append("Oresol") 
    THAY ĐỔI ĐƯỢC CẢ BIẾN LIST Ở BÊN NGOÀI LÀ VÌ KHI MÀ SỬ DỤNG PHƯƠNG THÚC VƠÍ
    LIST HAY DICTIONARY THÌ KHI LẤY ĐỐI SÓ ĐÓ THÊM HOẶC CẬP NHẬT TRONG HÀM THÌ CŨNG  SẼ THAY ĐỔI Ở NGOÀI HÀM
    + ĐỂ CÓ THỂ TAO MỘT BẢN SAO ĐỘC LẬP CỦA LIST MÀ KHÔNG ẢNH HƯỞNG ĐẾN LIST GỐC THÌ TA CÓ 2 CÁCH !
    ĐẦU TIÊN DÙNG *ARGS ĐỂ TẠO BẢN SAO CỦA LIST GOM LẠI THÌ LUPLE 
    + CÁCH 2 DÙNG PHƯƠNG THÚC CAO BẰNG [:]
    + CÁCH THỨ 3 SẼ LẦ DÙNG PHƯỜNG THỨC COPY()
    LỆNH new_prescription[0].replace("Panadol", "Paracetamol")KHÔNG THAY ĐỔI ĐƯỢC LÀ VÌ
    => ĐÂY LÀ LIST NÊN SẼ KHÔNG ĐỔI ĐƯỢC BẰNG REPLACE
    TA CẦN SỬA LẠI CÚ PHÁP Ở CÂU 3 Ở PHẦN THỨ INDEX 0 
"""
# Danh sách thuốc ngày hôm qua (Lịch sử bệnh án cần giữ nguyên)
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

# Hàm tạo và cập nhật đơn thuốc cho ngày mới
def update_prescription(old_prescription):
    # Lập trình viên cố gắng sao chép đơn thuốc sang ngày mới
    new_prescription = old_prescription[:]
    # Cố gắng đổi tên thuốc ở vị trí đầu tiên (index 0) từ Panadol thành Paracetamol
    new_prescription[0] = "Paracetamol"
    # Thêm thuốc mới cho ngày hôm nay
    new_prescription.append("Oresol")
    return new_prescription
    
# Hệ thống chạy cấp thuốc cho ngày hôm nay
today_prescription = update_prescription(yesterday_prescription)
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)