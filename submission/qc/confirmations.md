# Xác nhận và phạm vi

- A xác nhận kiểm/sửa group hai ảnh c1 và biên event, Save/export. Bản After có c1r ID0/14 occluded/pose, đã đối chiếu. A đã xem video/4ảnh trong quá trình gán/kiểm/sửa nhưng không nhớ mức kiểm riêng từng tiêu chí; không suy thành review toàn phiếu.
- B xác nhận group f00216/c2r, đủ8object/ảnh cùng group; sửa UIDc2r=g03-c2r-drv; Save/export After, QC kỹ thuật riêngc2=0flag. Chưa xác nhận review toàn video/4ảnh theo từng tiêu chí, không yêu cầu làm lại từ đầu.
- D xác nhận188–193 giữ A eyes_closed_event=unknown theo asymmetric→eye unknown thuộc UNOBSERVABLE; giữ overlap D=false. Sáu dòng bằng chứng trong adjudication_c1.csv.
- C xác nhận phone20–43 sai, frame44 đúng trường này. State mới hết24mismatch policy bằng9phone unknown và15gaze road; 15frame gaze road đã được B xác nhận đúng, không suy làreviewxong. Người dùng chọn State mới+Landmark checkpoint. Vấn đề mắt ở cấp cụm chưa chốt24ID, không cộng24lỗi điểm. Ba xác nhận môi/partial cũ đã mở lại, không giả đã sửa.
- C báo group/missing/eye aggregate hết flag; đối chiếu kỹ thuật đúng, chưa đủ tự ký các quyết định Before. Landmark mới thiếu44điểm đã bị loại, không dùng kết quả của nó làm bằng chứng sửa nhãn bản nộp.
- CVAT A2.83.0, BCommunity2.74.1; C/D Community 2.74.1 đã được người dùng xác nhận. Quyền dùng gói trong lab đủ căn cứ theo tài liệu, không suy quyền phát lại media/thương mại.

Xác nhận do người dùng chuyển lại, không có biên bản review riêng. Không tự điền pass/chữ ký/thời gian. Không hỏi lại từng tiêu chí sát hạn; mục thiếu căn cứ giữ chưa chốt và ghi hạn chế.

## Bổ sung xác nhận B

Người dùng xác nhận B đã xem đủ c3 frame20 và30–43 (15frame), gaze=road/phone_event=false đúng theo video. Phạm vi này đã chốt, không yêu cầu kiểm lại; không suy toàn phiếu đã review. Không có thời gian kiểm cụ thể được cung cấp nên không tự điền reviewed_at.

## Bổ sung partial và phiên bản

Người dùng xác nhận B đã kiểm kỹ video c3 frame472–479 và kết luận partial hợp lệ. Giữ event8frame pending, không tính positive. CVAT C/D đều Community2.74.1 như B. Không có timestamp thực tế nên không tự tạo. Người dùng yêu cầu không xử lý thêm Before/Landmarkc3; giữ unresolved/hạn chế, không xóa lỗi hoặc suy thành đúng.
