# Báo cáo checkpoint Day 21 — NHOM47, L2, g03

Gói g03 được cấp cho lab; LaPa dùng học thuật/giảng dạy phi thương mại, không phát lại media. Toolkit dms_lab 1.1.0, guideline dms-lab-v1.1. A gán c1/tổng hợp, B c2/reviewer, C c3/báo cáo, D độc lập c1-r2. CVAT A 2.83.0, B Community 2.74.1; C/D chưa xác nhận. Bài chưa chốt cuối.

## Kết quả trước/sau

| Chỉ số | Before | After | Overlap |
|---|---:|---:|---:|
| ZIP | 6 | 6 | 2 |
| State frame | 1440 | 1440 | 480 |
| Landmark point / face | 600 / 12 | 600 / 12 | 150 / 3 |
| Event | 6 | 5 | 2 |
| Blocker / error / review | 0 / 16 / 8 | 0 / 0 / 4 | 0 / 0 / 1 |

Normalize/check/compare đã chạy mới từ ZIP hiện tại và từ chính bản đóng gói. After đủ coverage, 0 normalization issues. State có 1429 frame visible, 11 outside ở c2. Before có 3 event confirmed, 2 pending, 1 review; After 3 confirmed, 2 pending. “Confirmed” ở events.csv là đạt ngưỡng công cụ, không phải chữ ký reviewer. 14 ZIP sạch metadata cá nhân, CRC hợp lệ, chỉ annotation. Bản public lược ID/URL máy chủ khỏi metadata, giữ Job 20 để ánh xạ c3; mọi dữ liệu annotation khớp nguồn.

## Ca khó, sửa lỗi và phân xử

- A sửa group hai ảnh c1, mỗi ảnh 50 điểm; sửa mốc eyes_closed từ 479 về 466. Event 466–479 dài 14 frame bị cắt cuối clip nên giữ pending. Hai flag conflict/duration chỉ là một lỗi event. After mới giữ occluded và đổi reason=pose cho c1r ID 0/14, đã đối chiếu XML/normalized; không tự xác nhận toàn bộ hình học ảnh.
- B xác nhận f00216 và LaPa c2r có 8 object/ảnh cùng group. Before bị ảnh hưởng 36 điểm ID 14–49 và 4 điểm ID 10–13; không thiếu điểm vật lý. After mới có face_uid=g03-c2r-drv đúng mẫu. B chưa xác nhận toàn phiếu QC.
- C: dữ liệu cho thấy sửa eye tổng hợp tại 174–178/193, loại event eyes_closed 125–139 chưa đủ 16 frame và sửa group 16 điểm mắt f00319. Đây là đối chiếu kỹ thuật; còn thiếu C/reviewer xác nhận. 24 điểm mắt f00178/f00233 đổi occluded/hand hoặc glasses thành visible/none cũng cần xem ảnh.
- C xác nhận ba flag review After hợp lệ: event 472–479 dài 8 frame là partial cuối clip, giữ pending; f00319 có moingoai ID 30–41 (12 điểm) và moitrong ID 42–49 (8 điểm), đều occluded/mask, 0 visible. Không suy thành tọa độ môi đã đúng.

Frame c1 188–193: A và D cùng closed/open, eye=unknown, review_reason=asymmetric, can_review=true; chỉ khác eyes_closed_event A=unknown, D=false. D xác nhận theo §4.1–4.2 và UNOBSERVABLE: **asymmetric → eye unknown → event unknown**. Giữ reference A, không sửa overlap D. Sáu dòng states.csv được đối chiếu trong qc/adjudication_c1.csv.

Agreement trên phần chung: **6/480 frame bất đồng = 0.0125**; **150/150 landmark trong dung sai**, NME=0.0043355311954098525 (Euclid/đường chéo face box tham chiếu). Event F1=1.0, TP=1, FP=0, FN=0 trên eyes_closed 18–33; loại một pending mỗi phía. Đây là đồng thuận, không phải accuracy hoặc kết quả cho toàn bộ nhãn.

## QC và giới hạn

Review Log: 25 issue ID, **11 fixed, 4 false_positive, 10 unresolved**. Fixed dựa xác nhận A/B; false_positive là flag đã được chủ nhãn xác nhận hợp lệ. Bằng chứng sửa reason/UID mới ghi riêng, không tạo flag giả. Reviewer/thời gian để trống. Phiếu 54 mục có **20 pass kỹ thuật, 2 fail, 32 chưa chốt**; không tự pass phần cần ảnh/video.

| Tầng, lỗi đã xác nhận / mẫu kiểm kỹ thuật | Before | After |
|---|---:|---:|
| State frame | 0/1440 | 0/1440 |
| Landmark point | 142/600 = 23.6667% | 0/600 |
| Event interval | 1/6 = 16.6667% | 0/5 |

Landmark gồm **140 lỗi group đã xác nhận (100 A + 40 B) + 2 lỗi reason c1r mới được A xác nhận sửa**. Mỗi (image_name, point_id) tính một lần; BAD_GROUP/MISSING_POINT_ID cùng nguyên nhân không cộng trùng. Còn 16 điểm group, 6 frame state và một event Before của C chưa đưa vào tử số xác nhận. Hai UID không phải lỗi điểm; 24 frame phone unknown không phải 24 event. Tỷ lệ trên chưa phải error rate sau review ảnh đầy đủ.

QC công cụ ra **Hold cả hai lượt** vì reference phân xử mới đủ c1 overlap, chưa đủ toàn mẫu (reference_ok=false); review_complete=false. qc.py xét gate thiếu reference **trước** ngưỡng >10%, nên Before vẫn Hold dù 140/600 group, hay 142/600 kể cả reason, đều vượt ngưỡng Rework (batch). Không sửa input để ép quyết định. Nếu gate được xác nhận đủ, công cụ sẽ xét tiếp tỷ lệ; không tự giả định gate đã đạt và không cần truy cập gold.

C chưa gửi bản cuối: f00319 ID 12/13 occluded nhưng reason=none; UID c3r còn g03-c3-drv; c3 20–43 có gaze=unknown/blur nhưng phone_event=false, policy yêu cầu unknown. Đúng 24 frame ở mỗi lượt, cùng tập frame, checker không báo. C/reviewer còn cần chốt các thay đổi Before và visibility; reviewer cần xem vị trí/đúng mặt, ngưỡng mắt, biên event, thiếu/thừa và phiên Save cuối. C/D bổ sung CVAT. Danh sách cụ thể ở qc/pending_confirmations.md. Chưa Release, chưa tag hoặc nộp LMS.
