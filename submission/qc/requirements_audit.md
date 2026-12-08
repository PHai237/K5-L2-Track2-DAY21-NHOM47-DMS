# Đối chiếu yêu cầu và rubric — checkpoint

Không tự chấm điểm; trạng thái dưới đây tách bằng chứng kỹ thuật và review thủ công.

| Yêu cầu | Trạng thái / bằng chứng |
|---|---|
| SUBMISSION: tên fork/lớp/nhóm | PHai237/K5-L2-Track2-DAY21-NHOM47-DMS; branch main; tag nộp day21-submission; nhóm thực hiện LMS |
| Manifest/nguồn/quyền | clips giữ nguyên; frame_map giữ schema/mapping, task_id local trống; assignments tối thiểu Job20; ATTRIBUTION và data_permission_audit |
| 6 Before + 6 After + 2 overlap | Đủ, annotations-only; CRC/metadata sạch; SHA256/provenance có inventory |
| Coverage/schema | 1440 state, 12 face, 600 point; 50 ID/7 cụm mỗi ảnh After; 0 normalization blocker; schema hash/version trong report |
| Normalize/check đúng ZIP | normalized toàn bộ After; qc/before và after đủ CSV/JSON/HTML; replayer kiểm từ chính bản public |
| Review Log ≥3 có quyết định/bằng chứng | 25 issue ID; 11 fixed, 2 hợp lệ, 12 unresolved C; giữ quyết định c1; reason/UID mới có ledger riêng |
| Phiếu A1–A8/B1–B7 | Đủ 54 dòng/đúng định nghĩa; 21 pass có căn cứ, 1 fail, 32 chưa đủ căn cứ; chưa tự ký reviewer |
| Agreement/độc lập/phân xử | c1-r2 độc lập giữ nguyên dữ liệu; 6/480 frame; 150/150 point; F1=1.0 trên 1 event; adjudication 6 dòng |
| QC Summary riêng tầng | Input có căn cứ, nhóm điểm không đếm trùng missing; 140 group + 2 reason A = 142; tool ra Hold/Hold vì reference scope chưa đủ |
| README/report/đóng góp | Lệnh CLI và replayer, phiên bản, 4 mã vai; report cô đọng cho phạm vi 1–2 trang, có ca khó/trước-sau/phân xử/hạn chế. Markdown không cố định số trang khi in |
| STUDENT_LAB §5: xuất/kiểm/sửa/xuất lại/overlap | Có bằng chứng xuất và thay đổi nhãn; nhận State C mới, bỏ Landmark mới thiếu44điểm và giữ checkpoint theo lựa chọn nhóm. Reviewer chưa đủ |
| §5.1 E1–E7 thực hành UI | Export chứng minh cấu trúc một số thao tác; không có căn cứ xác nhận từng thành viên đã thực hiện đủ UI exploration; không tự tạo log thao tác |
| Rubric nguồn/trace 10 | Đã kiểm kỹ thuật/phạm vi quyền; không suy quyền thương mại hoặc phát lại media |
| Rubric landmark 30 | Topology/ID/group After đạt kiểm kỹ thuật; C thiếu reason, UID còn sai mẫu; visibility/vị trí/ca khó cần người |
| Rubric state/event 25 | Đủ coverage/enum; Phone metadata khớp bằng9unknown+15gaze road; gaze15frame và partial c3 đã được B xác nhận. Quyết định Before chưa chốt giữ nguyên theo yêu cầu không xử lý thêm |
| Rubric QC 25 | Độc lập/phân xử/mẫu số có căn cứ; không coi flag biến mất hay agreement là accuracy; review chưa xong |
| Rubric báo cáo/tái lập 10 | Có lệnh/phiên bản/toolkit/guideline/đóng góp; app CVAT C/D còn thiếu; không tự dự đoán điểm |
| Bonus | Không làm/không yêu cầu điểm bonus |
| An toàn Git | Chỉ công cụ/tests/gitignore/TEST_RESULTS và submission; không media/.env/raw/backup/local task ID; Job20 giữ tối thiểu để tái lập |
| Bộ chốt | Dùng State C mới + Landmark checkpoint, QC Hold và hạn chế ghi rõ; pipeline/inventory sinh lại. Tag kiểm sau push; nhóm nộp LMS |

BLOCKERS.md là trạng thái toolkit/demo upstream, không dùng việc demo resolved để xác nhận QC nhóm hoặc LIVE_READY. Không sửa toolkit, không truy cập gold hay liên hệ CVAT trong lượt checkpoint.

Bộ chốt: State C mới + Landmark checkpoint; bỏ Landmark mới556 điểm. After đủ600 điểm/9đoạn unknown/4review/0error. Phone hếtmismatch bằng9unknown+15gaze road, 15frame gaze đã được B xác nhận đúng. Phiếu21pass có căn cứ/1fail/32chưa chốt. Không cộng44điểm thiếu của bản bị loại vào bản nộp.
