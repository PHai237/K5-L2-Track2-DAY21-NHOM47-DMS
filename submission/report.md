# Báo cáo Day 21 — NHOM47, L2, g03

Gói g03 được cấp cho lab; LaPa dùng học thuật/giảng dạy phi thương mại, không phát lại media. Toolkit dms_lab 1.1.0, guideline dms-lab-v1.1. A gán c1/tổng hợp, B c2/reviewer, C c3/báo cáo, D độc lập c1-r2. CVAT A 2.83.0, B Community 2.74.1; C/D Community 2.74.1 đã được người dùng xác nhận. Bài còn hạn chế review, không khẳng định Release.

## Bộ ZIP và kết quả

| Chỉ số | Before | After | Overlap |
|---|---:|---:|---:|
| ZIP | 6 | 6 | 2 |
| State frame | 1440 | 1440 | 480 |
| Landmark point / face | 600/12 | 600/12 | 150/3 |
| Event | 6 | 5 | 2 |
| Blocker / error / review | 0/16/8 | 0/0/4 | 0/0/1 |

Theo quyết định sát hạn, After dùng **State C mới + Landmark checkpoint**. Frame 21–29 (9 frame) đổi phone_event false→unknown; frame 20, 30–43 (15 frame) đổi gaze unknown→road, reason blur→none và can_review true→false, giữ phone=false. Hai keyframe explicit mới; frame 44 road/false không đổi. Hết 24 mâu thuẫn policy, B đã kiểm đủ15frame này và xác nhận gaze=road/phone=false đúng qua người dùng; không suy toàn phiếu đã review.

Landmark C mới chỉ có 556 điểm, thiếu 44 điểm mắt/môi và 5 MISSING_POINT_ID nên không nhận. Không tự bổ sung điểm hoặc sửa XML; giữ tệp bị loại local, không tính vào thống kê bài. Landmark checkpoint còn các vấn đề bên dưới. Before/Overlap giữ nguyên, không sửa CVAT/toolkit.

Pipeline chạy mới từ 14 ZIP public: CRC hợp lệ, chỉ annotation, metadata cá nhân rỗng; lược ID/URL máy chủ trên bản sao, giữ Job 20 để ánh xạ c3. Annotation khớp nguồn. After 0 normalization issue, 9 đoạn unknown thay vì 8; state có 1429 frame visible, 11 outside ở c2. Before có 3 event confirmed, 2 pending, 1 review; After 3 confirmed, 2 pending. Confirmed của công cụ là đạt ngưỡng, không phải chữ ký reviewer.

## Ca khó và thay đổi

- A sửa group hai ảnh c1, mỗi ảnh 50 điểm; biên eyes_closed 479→466. Event 466–479 dài 14 frame, chạm cuối clip nên giữ pending; hai flag conflict/duration là một lỗi event. c1r ID 0/14 được sửa thành occluded/pose, đã Save/export và đối chiếu XML mới.
- B xác nhận group f00216/c2r, đủ 8 object/ảnh cùng group. Before có 36 điểm ID 14–49 và 4 điểm ID 10–13 lệch group, không thiếu điểm vật lý; không cộng missing lần hai. UID c2r đã đúng g03-c2r-drv; B đã Save/export, QC kỹ thuật riêng 0 flag, chưa ký toàn phiếu.
- C đã đổi aggregate 174–178/193, bỏ event 125–139 dài 15 frame dưới ngưỡng 16 và sửa group 16 điểm f00319. Flag hết là bằng chứng kỹ thuật, chưa đủ chốt review Before. Mắt f00178/f00233 có 24 điểm đổi occluded→visible; C xác nhận vấn đề cấp cụm, chưa chốt từng ID nên chưa cộng 24 lỗi.
- Ba quyết định c3 hợp lệ trước đây đã mở lại: f00319 có 12 moingoai ID 30–41 và 8 moitrong ID 42–49 đều occluded/mask, 0 visible, cần xem lại căn cứ; partial eyes_closed472–479 dài8frame đã được B kiểm kỹ video, xác nhận hợp lệ; giữ pending. Vì giữ Landmark checkpoint, reason ID 12/13 vẫn none và UID c3r vẫn g03-c3-drv, khác mẫu g03-c3r-drv. Không tuyên bố đã sửa từ ZIP bị loại.

## Agreement và phân xử

c1 frame 188–193: A/D cùng closed/open, eye=unknown, reason=asymmetric, can_review=true; khác eyes_closed_event A=unknown, D=false. D xác nhận theo §4.1–4.2 và UNOBSERVABLE: **asymmetric→eye unknown→event unknown**. Giữ A, không sửa overlap. qc/adjudication_c1.csv đối chiếu đủ 6 frame.

Agreement phần chung: **6/480=0.0125** frame bất đồng; **150/150 điểm** trong dung sai, NME=0.0043355311954098525 (Euclid/đường chéo box tham chiếu). Event F1=1.0, TP=1/FP=0/FN=0 trên eyes_closed 18–33; loại một pending mỗi phía. Đây là đồng thuận, không phải accuracy hoặc kết quả cho toàn bộ 600 điểm/5 event.

## QC và hạn chế

Review Log có **11 fixed, 2 false_positive (partial c1/c3), 12 unresolved** (10 Before cũ + 2 quyết định môi C còn mở). Phiếu 54 mục: **21 pass có căn cứ, 1 fail A6 c3, 32 chưa chốt**, reviewer/time trống. B6 c3 chốt:15frame gaze và partial472–479 đều đã được B xác nhận; không suy toàn phiếu đã review. A đã xem video/4 ảnh khi gán/kiểm/sửa nhưng không nhớ mức kiểm từng tiêu chí; B xác nhận group/UID/Save/export, 15 frame gaze và partial c3; chưa xác nhận toàn phiếu. Không suy thành review đầy đủ hoặc yêu cầu làm lại từ đầu sát hạn.

| Lỗi đã xác nhận / phạm vi kiểm kỹ thuật | Before | After |
|---|---:|---:|
| 6 state fields theo frame | 0/1440 | 0/1440 |
| Landmark point | 142/600=23.6667% | 0/600 |
| Event interval | 1/6=16.6667% | 0/5 |

142 điểm = 140 group (100 A + 40 B) + 2 reason c1r, khóa ảnh/point duy nhất. Còn 16 điểm group, 6 state frame, 1 event Before C chưa đủ xác nhận. UID không quy thành 50 điểm lỗi. Before có 24/480 frame c3 sai thuộc tính phone; After hết mâu thuẫn bằng 9 phone unknown + 15 gaze road, không suy 15 state Before sai hoặc tính thành 24 event. Mẫu số event interval không đo trọn lỗi unknown theo frame. Tỷ lệ After không phải 100% đúng. Lỗi annotation, 4 flag review và 32 mục QC thiếu xác nhận là các loại khác nhau.

QC **Hold/Hold**: reference phân xử mới đủ c1, chưa đủ toàn mẫu; review_complete=false. qc.py xét gate thiếu reference trước ngưỡng >10%, nên Before Hold dù 142/600 vượt ngưỡng batch; không ép quyết định. Còn kiểm visibility/vị trí/đúng mặt, biên/thiếu-thừa event ; CVAT C/D đã xác nhận Community2.74.1. Quyền lab đủ căn cứ, không cần hỏi lại. Chi tiết ở counting.md và pending_confirmations.md; nhóm thực hiện bước nộp LMS.
