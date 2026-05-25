print("---hệ thống chẩn hóa dữ liệu---")

# input
patient_id = input("Mời bạn nhập vào mã bệnh nhân vd(BN001): ")
patient_temperature = float(input("Nhiệt độ cơ thể: "))
patient_heart_rate = int(input("nhịp tim: "))

# output
print("---Kết quả chuẩn hóa dữ liệu---")

print("Mã bệnh nhân: ", patient_id.upper())

print(f"Nhiệt độ cơ thể: {patient_temperature} độ C")
print("kiểu dữ liệu hệ thống ghi nhận: ", type(patient_temperature))

print(f"nhịp tim: {patient_heart_rate} nhịp/phút")
print("kiểu dữ liệu hệ thống ghi nhận: ", type(patient_heart_rate))



# theo em giải pháp phù hợp nhất trong môi trường này là mình sẽ ép kiểu dữ liệu ngay chỗ input luôn
# vì kiểu dữ liệu phải được xác định ngay bước nhập vô, tránh rườm rà code dài dòng phiền phức

# Tiêu chí so sánhGiải pháp 1: Ép kiểu trực tiếp lúc InputGiải pháp 2: Ép kiểu qua biến trung gianSố lượng biến (Bộ nhớ)Tối ưu hơn. Dữ liệu được ép kiểu và nạp thẳng vào biến chính, không sinh ra các biến rác tạm thời.Tốn bộ nhớ hơn. Phải tạo thêm các biến trung gian để giữ chuỗi thô trước khi chuyển đổi.Độ ngắn gọn của codeRất ngắn gọn. Gom quá trình nhận dữ liệu và chuyển đổi kiểu dữ liệu vào cùng một dòng lệnh.Dài dòng. Tách biệt việc nhập dữ liệu và việc ép kiểu thành nhiều dòng lệnh độc lập.Khả năng dễ debug (Dò lỗi)Trung bình. Nếu người dùng nhập sai định dạng (ví dụ nhập chữ vào ô nhiệt độ), chương trình sẽ báo lỗi ValueError ngay tại dòng input đó.Dễ hơn một chút. Có thể đặt điểm kiểm tra (breakpoint) giữa bước nhập dữ liệu thô và bước ép kiểu để xem chuỗi gốc người dùng nhập là gì.

# # 4. Chốt lựa chọn: Giải pháp phù hợp nhất trong môi trường bệnh viện
# Lựa chọn: Giải pháp 1 (Ép kiểu trực tiếp ngay tại vị trí Input) là giải pháp phù hợp nhất.

# Giải thích lý do (Phát triển dựa trên ý của bạn cực kỳ thuyết phục):

# Chặn dữ liệu lỗi ngay từ cửa ngõ (Fail-Fast): Môi trường y tế đòi hỏi sự chính xác tuyệt đối. Việc ép kiểu ngay tại hàm input() giúp hệ thống lập tức phát hiện nếu điều dưỡng hoặc bác sĩ gõ nhầm ký tự chữ vào ô dữ liệu số (Ví dụ: gõ nhầm nhịp tim thành "8o" thay vì "80"). Hệ thống sẽ dừng lại hoặc báo lỗi ngay lập tức, ngăn chặn việc đẩy dữ liệu rác vào các tầng xử lý logic sâu hơn phía sau.

# Tối ưu hóa mã nguồn (Code Clean): Tiết kiệm số dòng code giúp chương trình vận hành nhẹ nhàng, sáng sủa, dễ bảo trì. Giảm thiểu nguy cơ gọi nhầm tên biến thô chưa ép kiểu trong suốt quá trình tính toán hoặc chẩn đoán y khoa về sau.

# Tốc độ xử lý: Việc loại bỏ các biến trung gian giúp tối ưu hóa bộ nhớ RAM của hệ thống quản lý bệnh viện (HIS), đảm bảo phần mềm hoạt động mượt mà khi phải tiếp nhận hàng ngàn ca nhập liệu cùng một lúc.