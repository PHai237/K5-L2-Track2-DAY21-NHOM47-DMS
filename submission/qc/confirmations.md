# Xác nhận nhóm do người dùng chuyển lại

- A xác nhận kiểm/sửa c1: group hai ảnh và mốc event; bản After mới sửa reason=pose cho c1r ID 0/14, giữ occluded, đã Save/export. XML và normalized mới khớp.
- B xác nhận sửa group f00216/c2r, cả 8 object/ảnh cùng group. Tác động Before 36+4=40 điểm, không đếm thêm MISSING_POINT_ID. After mới có UID c2r=g03-c2r-drv. B cho biết QC riêng c2 After 0 flag, kiểm gộp cũng không có flag c2/c2r; chưa có ký toàn phiếu.
- D xác nhận c1 188–193: asymmetric → eye unknown thuộc UNOBSERVABLE → eyes_closed_event unknown trên reference; giữ A và overlap D=false. qc/adjudication_c1.csv đối chiếu đủ 6 frame.
- C xác nhận đúng ba review After: partial 472–479, 12 moingoai và 8 moitrong occluded/mask ở f00319. Chưa xác nhận đủ lỗi Before hoặc gửi bản sửa cuối.
- CVAT A 2.83.0, B Community 2.74.1; C/D chưa xác nhận. Quyền dùng trong phạm vi gói lab đủ căn cứ theo tài liệu, không suy quyền ngoài lab.

Không có biên bản review riêng; nhóm trao đổi qua tin nhắn theo lời người dùng. Không gán reviewer/thời gian quan sát hoặc giả lập việc kiểm hình ảnh. Backup và bằng chứng cũ giữ local; chỉ công bố bằng chứng nhãn và mã vai.
