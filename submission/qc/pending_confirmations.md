# Phần chưa chốt trong bản nộp

1. A/B: giữ các xác nhận sửa/Save/export đã có; không suy thành review đầy đủ. Checklist tham chiếu review_AB_pending.csv có11mục/người; không yêu cầu kiểm lại từ đầu. Không điền reviewer/time thay thành viên.
2. C: bản nộp giữ Landmark checkpoint. Cần kiểm/sửa visibility mắt f00178/f00233 theo từngID (24ứng viên chưa xác nhận lỗi), môi f00319, reason ID12/13 vàUIDc3r. Partial472–479 cần xem video. State đã hết mismatch phone bằng9unknown+15gaze road; 15frame gaze đã được B xác nhận đúng, không yêu cầu tự sửa XML hoặc giả đã review.
3. ReviewLog còn13unresolved (10Before cũ +3quyết định môi/partial mở lại),11fixed và1hợp lệc1. Flag biến mất không tự thành lỗi đã xác nhận sửa. Reference/review chưa đủ phạm vi; QC Hold/Hold.
4. C/D còn thiếu phiên bản CVAT. A/B đã có phiên bản và quyềnlab đủ căn cứ, không hỏi lại.
5. Nhóm nộp bộ State C mới + Landmark checkpoint theo quyết định sát hạn; không dùng Landmark mới thiếu44điểm, không thay Before/Overlap. Sau hạn, chỉ cập nhật/nộp lại khi coach cho phép; không ghi đè tag tùy ý.

Đã loại khỏi danh sách thiếu:15frame c3 (20,30–43) gaze=road/phone=false, B đã kiểm đủ và người dùng xác nhận. Không yêu cầu xem lại.
