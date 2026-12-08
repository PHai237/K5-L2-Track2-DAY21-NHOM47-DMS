# Phạm vi giữ lại và phần không xử lý thêm

Đã chốt theo xác nhận người dùng: B kiểm đủ15frame c3 gaze=road/phone=false; B kiểm kỹ partial472–479 và xác nhận hợp lệ. CVAT C/D đều Community2.74.1 như B. Không yêu cầu kiểm lại các phần này.

Theo yêu cầu người dùng, không tiếp tục xử lý quyết định Before và Landmark c3. Giữ nguyên bằng chứng/chưa chốt thay vì xóa hoặc đổi thành nhãn đúng: các vấn đề visibility mắt/môi, reason ID12/13 và UIDc3r còn trong Landmark checkpoint;12issue unresolved vẫn được lưu.

Các mục QC khác chưa có xác nhận đầy đủ giữ như hiện tại, không hỏi thêm từng tiêu chí. Phiếu21pass có căn cứ (20kỹ thuật+1B6c3),1fail A6c3,32chưa chốt. Reviewer/time của toàn phiếu không tự điền. QC Hold/Hold vì review/reference chưa đủ toàn mẫu; không ép Release.

Không sửa ZIP, annotation, Before/Overlap hoặc toolkit. Tag đã nộp giữ nguyên; việc cập nhật/nộp lại sau hạn theo quy định coach, không tự ghi đè tag.
