# Phạm vi dữ liệu đã đối chiếu

Đối chiếu tại local từ RULES.md, SUBMISSION.md, data/README_day21-g03.md, data/ATTRIBUTION.md, data/manifests/clips.csv và sources.yaml. Không suy thêm quyền từ nguồn Internet hoặc tự xác nhận việc nhóm đã tuân thủ mọi thao tác trước đây.

| Phần gói | Số mẫu | Mã giấy phép / permission_ref trong manifest | Phạm vi ghi trong gói |
|---|---:|---|---|
| Video tổng hợp c1/c2/c3 | 3 video | CC0-synthetic / perm-synth-0001 | teaching, annotation; nguồn synthetic cho phép redistribute |
| Anchor tổng hợp | 9 ảnh | đi cùng 3 clip synthetic | Chỉ nộp annotation theo SUBMISSION; media giữ local |
| LaPa c1r/c2r/c3r | 3 ảnh | LaPa-non-commercial-teaching / lapa-licence-teaching | học thuật/giảng dạy phi thương mại; redistribute=false; không phát lại ảnh, không đưa ảnh lên repo public hoặc dịch vụ ngoài |

Các dòng clip đều khớp license_id, permission_ref, source_id với catalog nguồn đi kèm gói. SUBMISSION yêu cầu ZIP annotations-only, không kèm media; 14 ZIP trong submission có CRC hợp lệ, chỉ chứa annotations.xml và wrapper hợp lệ, owner/assignee đã rỗng. Giữ permission_ok=true cho phạm vi bài lab này. Đây không phải quyền triển khai thương mại, phát hành media hoặc xác nhận nhóm chưa từng gửi ảnh đi nơi khác.

A8 còn kiểm đúng người theo ảnh/video. Bản After mới c2r đã có UID g03-c2r-drv; c3r còn g03-c3-drv so mẫu g03-c3r-drv. Điểm tâm chỉ định nằm trong box chỉ chứng minh quan hệ hình học với metadata, không đủ kết luận đúng người. Không biến UID thành lỗi 50 điểm hoặc yêu cầu quyền ngoài phạm vi lab đã xác minh.
