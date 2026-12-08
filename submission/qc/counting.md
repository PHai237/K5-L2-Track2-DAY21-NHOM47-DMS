# Cách đếm và giới hạn

Mẫu kiểm kỹ thuật riêng tầng: 1440 state frames, 600 landmark points, 6/5 event intervals Before/After. Không cộng các mẫu số; chưa review toàn bộ ảnh/video nên đây là mức lỗi có xác nhận trên phạm vi kiểm kỹ thuật, không phải accuracy.

Before có 156 điểm ảnh hưởng group: c1 f00081 ID0–49=50, c1 f00191 ID0–49=50, c2 f00216 ID14–49=36, c2r ID10–13=4, c3 f00319 ID14–29=16. A xác nhận 100, B 40; C 16 chưa đủ xác nhận. After group=0. MISSING_POINT_ID là thiếu trong group face, điểm vẫn có trong ảnh; không cộng vào BAD_GROUP lần hai. Khóa (image_name, point_id) duy nhất.

A mới xác nhận sửa reason c1r ID0/14 từ occluded/none thành occluded/pose. Hai khóa khác 140 điểm group, nên Before **142/600=23.6667%** (140 group +2 reason). After 0/600 lỗi điểm có xác nhận còn tồn tại, không phải đúng 100%. UID c2r/c3r là metadata face, không quy thành50 điểm lỗi. Giữ Landmark checkpoint nên C còn reason ID12/13, UID c3r và visibility chưa chốt. 24 điểm mắt chỉ là ứng viên cấp cụm; môi20 điểm mở lại, chưa kết luận sai từng điểm.

Ledger error_units.csv có166 đơn vị:158 point (156 group+2 reason A),6 state frame,2 event kỹ thuật. Xác nhận tách riêng khỏi đối chiếu kỹ thuật. State chỉ dùng eye_left,eye_right,eye,mouth,head,gaze. Sáu frame C174–178/193 chưa đủ xác nhận; tử số 0/1440. Không cộng6 bất đồng A/D thuộc event attribute vào state lỗi của Before/After.

Hai flag conflict/duration c1 cùng lỗi biên event479→466, chỉ1 event lỗi: Before1/6, After0/5. Event C125–139 dưới16frame chưa có xác nhận đầy đủ. Partial c1 và c3 đều hợp lệ theo xác nhận đã có; giữ pending và loại khỏi positive F1, không tính lỗi.

Before c3 20–43 có24/480 frame gaze unknown/phone false được C xác nhận sai policy. State mới:21–29(9frame) phone unknown;20,30–43(15frame) gaze road/phonefalse, reason none/can_reviewfalse. Hết24 mismatch policy, frame44 không đổi. B đã kiểm đủ15frame gaze road và xác nhận đúng, không suy15 state Before sai hoặc dựng24 event. Tầng event interval6/5 không đo đầy đủ thuộc tính unknown theo frame; ghi riêng giới hạn này, không báo accuracy.

Landmark C mới thiếu44 điểm (8+16mắt,20môi), tổng556 và5missing, đã bị loại theo lựa chọn người dùng. Bản nộp dùng600 điểm Landmark checkpoint, nên không cộng44 lỗi bản bị loại vào tử số bản nộp. State C mới được nhận, Before/Overlap không thay.

## Vì sao QC là Hold

decide trong dms_lab/qc.py xét permission/reference/guideline, critical_unresolved và mẫu số rỗng trước; thiếu gate thì trả Hold. reference_ok=false vì chỉ phân xử đủc1, chưa đủ toàn mẫu; không cần truy cập gold, không tự bật true. Sau đó mới xét systemic hoặc >10% → Rework(batch),5–10% → partial, rồi coverage/review_complete. Before Hold dù142/600 và1/6 vượt10%; After Hold cùng gate, review_complete=false. Không ép Release hoặc đổi gate để đạt quyết định mong muốn.
