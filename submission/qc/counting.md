# Đơn vị và tử số QC

Mẫu kiểm kỹ thuật Before/After: 1440 state frames; 600 landmark points; 6/5 event intervals xuất ra, kể cả pending/review. Không cộng mẫu số khác tầng; event cohort thay đổi vì một ứng viên bị loại. Chưa review toàn bộ ảnh/video nên các tỷ lệ là số lỗi có xác nhận trên phạm vi kỹ thuật, không phải accuracy hay tỷ lệ sau review đủ.

| Before landmark group | ID | Điểm | Xác nhận |
|---|---|---:|---|
| c1 f00081 | 0–49 | 50 | A |
| c1 f00191 | 0–49 | 50 | A |
| c2 f00216 | 14–49 | 36 | B |
| c2r LaPa | 10–13 | 4 | B |
| c3 f00319 | 14–29 | 16 | Chưa có C/reviewer |

Group kỹ thuật Before = 156/600, trong đó **140 đã xác nhận**, còn 16 chờ. After group = 0. Điểm vẫn tồn tại trong ảnh; MISSING_POINT_ID là thiếu trong group face. Khóa `(image_name, point_id)` chỉ đếm một lần, không cộng BAD_GROUP và MISSING_POINT_ID. B xác nhận cả 8 object/ảnh, không phải 8 điểm lỗi hay 7 flag = 7 lỗi.

**Cập nhật reason:** A đã sửa/Save/export c1r ID 0/14 từ occluded/none sang occluded/pose, xác minh XML và normalize mới. Hai khóa này khác hoàn toàn 140 khóa group. Vì cùng là lỗi ở tầng landmark đã được chủ nhãn xác nhận sửa, tử số Before toàn tầng phải là **142/600 = 23.6667%**, không tiếp tục bỏ sót hai điểm reason. Số **140/600 = 23.3333%** vẫn đúng cho riêng lỗi group đã xác nhận. After 0/600 là lỗi đã xác nhận còn tồn tại, không phải 100% đúng. UID c2r sửa đúng mẫu nhưng là metadata face, không quy 50 điểm thành lỗi; C còn UID c3r và hai reason khác, để riêng chưa xác nhận.

Ledger error_units.csv có 166 đơn vị: 158 điểm (156 group + 2 reason A), 6 frame state, 2 event kỹ thuật. Các lỗi mới của C ghi riêng metadata_findings/event_policy_checks, chưa thêm giả vào confirmed_errors. Mỗi khóa điểm trong ledger là duy nhất.

State chỉ dùng eye_left, eye_right, eye, mouth, head, gaze. Sáu frame C đổi eye tại 174–178/193 chưa xác nhận nên tử số 0/1440. Sáu bất đồng A/D chỉ khác event attribute, không cộng vào lỗi state của Before/After. Hai flag biên/conflict c1 là **một event lỗi**, Before 1/6, After 0/5; không đếm thêm 13 frame event thành lỗi state. Event C 125–139 đổi true→false chưa có xác nhận đầy đủ nên để riêng. Partial c1/c3 hợp lệ không là lỗi và không tính positive trong event F1.

c3 20–43 gaze unknown/phone false là 24 frame ở từng lượt, cùng 24 vị trí, không phải 48 vị trí hoặc 24 event. Policy yêu cầu unknown, không dựng interval true mới. Event denominator 6/5 không bao phủ hết lỗi thuộc tính unknown; B6 fail và review_complete=false giữ hạn chế này rõ ràng.

## Vì sao Before là Hold

Theo dms_lab/qc.py, decide kiểm permission/reference/guideline, critical_unresolved và mẫu số rỗng trước; có gate thiếu thì trả Hold ngay. reference_ok=false vì phân xử c1 chưa đủ toàn mẫu; không cần hoặc truy cập gold để khắc phục, nhóm phải bổ sung review/phân xử đủ phạm vi. Sau các gate mới xét systemic hoặc rate >10% → Rework (batch), 5–10% → Rework (partial), rồi coverage/review_complete. Vì vậy Before Hold dù 140/600 group và 142/600 toàn tầng đều >10%; After Hold cùng gate, chưa được suy thành Release. Không thay gate chỉ để đạt quyết định mong muốn.
