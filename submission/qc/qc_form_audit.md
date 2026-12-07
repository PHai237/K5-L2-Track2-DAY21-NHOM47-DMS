# Phiếu QC tại checkpoint

54 dòng đúng template: 3 clip × 15 mục A1–A8/B1–B7; 3 ảnh thật chỉ A6–A8. **20 pass kỹ thuật, 2 fail, 32 trống**. Hai fail là B6 c3 (24 frame phone unknown) và A6 c3 (2 điểm occluded thiếu reason). A6 c1r hết lỗi reason sau A sửa, trở về chưa chốt do chưa đủ kiểm visibility toàn ảnh; không tự pass. A8 c2r có subcheck UID đạt sau B sửa, toàn mục còn chờ đúng mặt.

qc_form_checks.csv có 87 thành phần: 49 kỹ thuật pass, 2 kỹ thuật fail (reason c3, UID c3r), 33 chờ người, 3 xác nhận chủ nhãn (hai group B, phân xử D). B6 phone được ghi fail trong phiếu/event_policy_checks; số subcheck không phải số lỗi hoặc tổng số mục QC. Reviewer và reviewed_at đều trống.

| Mục | Bằng công cụ | Còn phải quan sát/xác nhận |
|---|---|---|
| A1/A4/A5 | Enum/một dòng frame, modality manifest, reason/can_review | Pass kỹ thuật không chứng minh khớp ảnh |
| A2/A3 | Enum/phân bố, metadata che khuất | Độ mở mí theo ngưỡng, căn cứ che khuất |
| A6 | 50 ID/7 cụm/group; outside/reason; A reason đã sửa | Visibility theo ảnh; C cung cấp reason ID 12/13 |
| A7 | Finite/trong biên ảnh | Đúng vị trí/hình học/dung sai |
| A8 | Quyền lab/role/UID; UID c2r đạt, c3r chưa đạt | Đúng mặt thật; sai UID không tự chứng minh sai người |
| B1/B2/B7 | Khoảng, ngưỡng/partial, export/version/hash | Pass kỹ thuật không thay kiểm video |
| B3/B4/B5 | Mốc attribute, khớp event-state true, không overlap | Biên thật ≤3 frame, event thiếu/thừa, Save/phiên cuối |
| B6 | Partial/unknown/outside; phân xử D đủ phần c1 | C sửa phone unknown; không tự mở rộng xác nhận |

Không yêu cầu người tính lại count/hash đã kiểm. Ba flag review After C xác nhận hợp lệ giữ nguyên; 10 unresolved Before của C không tự đổi fixed do flag biến mất.
