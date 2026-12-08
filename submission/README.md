# Day 21 — NHOM47, L2, g03

**Bộ chốt theo lựa chọn nhóm: State C mới + Landmark checkpoint.** QC Before/After vẫn Hold; reviewer chưa hoàn tất phiếu. Không khẳng định đã nộp LMS; nhóm thực hiện bước đó sau khi kiểm tag trên GitHub.

## Phân công và phiên bản

| Thành viên | Đóng góp |
|---|---|
| A | Gán c1; kiểm, sửa group/biên event và reason c1r; data engineer, tổng hợp bài. |
| B | Gán c2; xác nhận sửa group hai ảnh, kiểm 8 object/ảnh cùng group; sửa UID c2r; được phân công reviewer, chưa chốt toàn phiếu. |
| C | Gán c3, gửi After và State mới; phụ trách báo cáo. Landmark mới thiếu điểm không nhận, giữ checkpoint; hai quyết định môi còn mở, partial đã được B xác nhận. |
| D | Gán độc lập c1-r2; xác nhận phân xử 188–193, giữ bản overlap độc lập. |

Đóng góp theo thông tin nhóm cung cấp, không thay chữ ký reviewer. CVAT A **2.83.0**, B **Community 2.74.1**; C/D **Community 2.74.1**, người dùng xác nhận cùng phiên bản B. Export XML **1.1** không phải phiên bản ứng dụng. Toolkit **dms_lab 1.1.0**, guideline **dms-lab-v1.1**, Python kiểm lại **3.11.9/Windows/UTF-8**. Toolkit/config giữ nguyên; nguồn toolkit trước checkpoint là commit `b5a03cf13103a3ca6f6b0ad95ea4824cacbbbe41`.

Gói được cấp gồm 3 video tổng hợp, 9 anchor tổng hợp, 3 ảnh LaPa. Quyền dùng trong lab đủ căn cứ theo RULES.md và tài liệu gói; LaPa chỉ học thuật/giảng dạy phi thương mại, không phát lại ảnh. `manifest/ATTRIBUTION.md` giữ nguồn; không suy quyền ngoài phạm vi này. `qc/data_permission_audit.md` ghi đối chiếu. Bài chỉ có nhãn/báo cáo, không có media/gói nguồn/backup.

## ZIP và manifest public

Đủ **6 Before + 6 After + 2 overlap**, giữ tên ZIP. Dữ liệu dùng là các ZIP hiện tại; After đã có reason `pose` của A ở c1r ID 0/14 và UID `g03-c2r-drv` của B. Before và overlap nguồn giữ nguyên.

Owner/assignee đã rỗng. Trên **bản sao đóng gói**, chỉ làm rỗng nội dung metadata `meta/task/id`, các `segments/segment/id` và `url`; làm rỗng `meta/job/id` của job ảnh không cần ánh xạ. Giữ Job 20 của video c3 vì bắt buộc để tái lập. Không đổi task name, label, attribute, track/image ID, group, frame hoặc tọa độ. So byte ngoài các trường metadata cho phép và so cây XML độc lập đều đạt. ZIP nguồn local không bị ghi. SHA256 bản public khác nguồn vì lược metadata: `qc/zip_provenance.csv` lưu cả hai; `qc/source_zip_sha256.json` là hash ZIP **đóng gói**. Hash XML trong normalization report khác loại hash ZIP.

`clips.csv` giữ nguyên toàn bộ; `frame_map.csv` giữ header/mã clip/mapping nhưng để trống cột task_id local. `assignments.csv` giữ đúng schema và chỉ dòng cần thiết:

```csv
group_id,clip_id,task_type,task_id,job_id,annotator_id,replica,manifest_version
g03,g03-c3,state,,20,C,1,1cd8a9d3deb2
```

Before c3 là **CVAT Job export**. Toolkit đọc Job 20 trong XML và tra dòng trên để ra g03-c3; không suy tên ZIP hay dùng ID trên máy coach. Task exports khác được ánh xạ bằng tên task, job ảnh bằng tên ảnh trong frame_map. Luôn truyền `--manifest submission/manifest`; bỏ mapping này phải báo blocker, không đoán. Trường/schema bắt buộc không bị xóa. Link job local không đưa vào CSV/HTML public; tra clip/frame/tên ảnh khi review trên máy chủ clip.

## Tái lập từ bản đóng gói

Chạy tại gốc repo, cài `requirements.txt`, kích hoạt môi trường Python. Không cần CVAT hay ảnh/video. Output phải là thư mục mới để giữ bằng chứng cũ.

```powershell
$env:PYTHONUTF8 = '1'
python scripts/sanitize_exports.py  # dry-run ZIP làm việc local; không sửa nguồn
python submission/reproduce.py --out work/replay_nhom47_checkpoint
```

`reproduce.py` kiểm SHA256 inventory, CRC/metadata của 14 ZIP, rồi chạy các lệnh tương đương dưới đây và so toàn bộ CSV normalized After, CSV/JSON/HTML Before/After, agreement và QC summary với bản đóng gói. Dừng khi sai khác. Chọn `$Run` chưa tồn tại:

```powershell
$Run = 'work/replay_nhom47_manual'
foreach ($Stage in @('before','after','overlap')) {
    python -m dms_lab normalize --config config/lab.yaml --input "submission/exports/$Stage" --manifest submission/manifest --out "$Run/normalized/$Stage"
    if ($LASTEXITCODE -ne 0) { throw 'normalize failed' }
    python -m dms_lab check --config config/lab.yaml --input "$Run/normalized/$Stage" --out "$Run/qc/$Stage"
    if ($LASTEXITCODE -ne 0) { throw 'check failed' }
}
python -m dms_lab compare --config config/lab.yaml --ref "$Run/normalized/after" --pred "$Run/normalized/overlap" --intersect --out "$Run/qc/agreement.json"
python -m dms_lab qc --input submission/qc/qc_input_after.yaml --before submission/qc/qc_input_before.yaml --out "$Run/qc/qc_summary.json"
```

Các NOTE overlap không có c2/c3/LaPa là đúng phạm vi 3 anchor chung. Before/After không được thiếu coverage. Các khóa provenance JSON `config`, `manifest_dir`, `reference`, `prediction` được ghi thành đường dẫn public tương đối bằng `canonicalize` trong reproduce.py; khi so kết quả mới, chỉ bỏ khác biệt bốn đường dẫn này. Không chuẩn hóa lại giá trị annotation hoặc metric. `inventory_sha256.csv` bao phủ mọi tệp bài trừ chính inventory và cache Python. `.gitattributes` giữ nguyên byte toàn bộ `submission/`, tránh Git đổi CRLF/LF làm lệch SHA256 khi checkout.

## QC và phần còn chờ

`qc/requirements_audit.md` đối chiếu SUBMISSION, quy trình §5 và rubric §7; `qc/pending_confirmations.md` là danh sách cần người. `normalized/` sinh từ đúng After public mới; `qc/before`, `qc/after` là report sinh lại. Review Log giữ quyết định c1, thêm xác nhận B/D và bằng chứng A/B mới riêng ở `qc/fix_evidence_20261208.csv`. Không coi flag biến mất là review xong. Bằng chứng cũ nguyên gốc và backup ZIP còn local ngoài Git; bản evidence public chỉ lược định danh/liên kết local và thay tên người bằng mã vai.

Phiếu: **54 dòng = 21 pass (20 kỹ thuật + B6 c3 có xác nhận B) + 1 fail + 32 chưa chốt**; reviewer/thời gian trống. Tách 87 subcheck: 49 kỹ thuật pass, 2 kỹ thuật fail, 33 chờ người, 3 xác nhận chủ nhãn phạm vi hẹp. Phone C20–43 đã sửa; B6c3 đã chốt theo xác nhận B về gaze và partial. A6c3 vẫn thiếu reason, UIDc3r chưa đúng mẫu do giữ Landmark checkpoint. Không suy 0 checker error thành nhãn chính xác hoặc Release.

Before có **140 điểm group** (100 A + 40 B), nay cộng **2 điểm c1r thiếu reason được A xác nhận sửa** thành **142/600** điểm lỗi đã xác nhận, không trùng khóa; After 0/600 lỗi có xác nhận. `qc/counting.md` giải thích riêng từng tầng và thứ tự Hold trước Rework của qc.py. Agreement là đồng thuận, không phải accuracy. Không làm bonus, không truy cập gold, không sửa CVAT.

## Bộ chốt sát hạn

Nhóm chọn **State C mới + Landmark checkpoint**. State mới: frame21–29 (9frame) đổi phone false→unknown; frame20,30–43 (15frame) đổi gaze unknown→road, reason blur→none, can_review true→false và giữ phone=false. Hai keyframe explicit mới; frame44 không đổi. Hết24 mâu thuẫn policy, 15frame gaze road đã được B xác nhận đúng; không tuyên bố review xong. Unknown.csv tăng8→9đoạn; vẫn1440 states/600 points/12 faces/5 events.

Landmark C mới không nhận vì chỉ556/600 điểm và5 MISSING_POINT_ID. Dùng Landmark checkpoint đủđiểm theo lựa chọn người dùng; không lấy sửa trong ZIP bịloại để nói bảnnộp đãsửa. Các vấnđề mắt/môi/reason/UIDc3r vẫn ghi còn thiếu. Before/Overlap giữ nguyên. Xem qc/export_selection.md.

Review Log:11 fixed,2 false_positive(partial c1/c3),12 unresolved. Hai quyếtđịnh môi C còn mở; partial đã được B xác nhận;24điểm mắt chưa chốt từng ID nên chưa cộng tửsố. Phiếu21 pass có căn cứ/1 fail/32 chưa chốt, reviewer/time trống. A/B có xácnhận sửa/Save/export phạmvi cụthể, không suy reviewđầyđủ và không hỏi lại từng tiêu chí sát hạn. Checklist qc/review_AB_pending.csv chỉ là thamchiếu; phần thiếu ở qc/pending_confirmations.md.
