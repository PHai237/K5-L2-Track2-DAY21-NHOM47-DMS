# Lựa chọn ZIP chốt bài

Người dùng đã chọn **State C mới + Landmark checkpoint**, do sát hạn. Hai tệp mới nhất trong Downloads được đọc XML: video Job20/c3 đủ480frame; landmark Job21 có đúng4ảnh c3/c3r. Không suy mapping từ tên tải về.

State mới được nhận: frame21–29(9) đổi phone false→unknown; frame20,30–43(15) đổi gaze unknown→road, reason blur→none, can_review true→false, phone vẫnfalse. Hai keyframe explicit mới; frame44 khôngđổi. Metadata hết24mismatch policy, 15frame gaze road đã được B kiểm video và xác nhận đúng qua người dùng. Landmark mới không nhận: chỉ556point thay vì600,5 MISSING_POINT_ID tương ứng8mattrai f00178+16mắt f00233+20môi f00319. Không tự bổ sung điểm/sửaXML. Tệp bị loại và backup giữ local/ignored.

Landmark c3 trong bài là phiên checkpoint đủ50ID/ảnh: các vấn đề visibility mắt/môi, reason ID12/13, UIDc3r vẫn còn. Không lấy sửa UID/reason có thể có trong ZIP bị loại để tuyên bố bản nộp đã sửa. Before/Overlap nguồn và dữ liệu overlap độc lập không thay. Công cụ không sửa CVAT/toolkit; chỉ sanitize và lược metadata định danh trên bản public, dữ liệu annotation được đối chiếu khớp.
