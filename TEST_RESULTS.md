# Test results (run for real, 2026-11-30)

Machine: macOS 26 (Darwin 25.5, Apple Silicon). CVAT Community 2.75.1 (Docker, localhost:8080). No GPU.

## Kiểm lại sau khi sửa xác thực và rubric ngày 06/12/2026

| Phần kiểm | Kết quả |
|---|---|
| Setup trên bản clone sạch | Windows PowerShell, Python 3.11.9, CVAT Community v2.75.0. Chuẩn bị gói g03 rồi chạy preflight bằng PAT lưu trong `.env`, đạt 29 kiểm tra, 0 FAIL, 0 WARN. Token cũ và tài khoản CVAT local cũng xác thực thành công. |
| Bài nộp từ CVAT local | Tạo 8 task, nhập nhãn mô phỏng qua API, xuất 6 ZIP before, 6 ZIP after và 2 ZIP overlap. Chạy `normalize`, `check`, `compare --intersect` và `qc`. Gom bài theo hướng dẫn PowerShell, cấu hình Git trong bản clone và push vào Git local. Coach clone đúng tag `day21-submission` và chấm 96/96 điểm tự động, 0 cờ. |
| Kiểm rubric và bài lỗi | Bảng đóng góp tiếng Việt đạt 2/2. Lặp tên vai nhận 0/2 điểm đóng góp, ghi từ `guideline` mà thiếu số phiên bản nhận 0/2 điểm phiên bản. Bài thiếu `qc_summary.json` nhận 94/96 và `review`. ZIP hỏng nhận `error` và để trống điểm. |
| Test tự động | Student đạt 84 test, bỏ qua một test live. Coach đạt 31 test, bỏ qua một test symlink trên Windows. Diễn tập offline đạt. |

Lượt QA dùng nhãn mô phỏng và Git local. Thao tác gán tay và nộp trên LMS chưa được kiểm trong lượt này.

## CVAT local trên Windows ngày 06/12/2026

| Phần kiểm | Kết quả |
|---|---|
| CVAT Community v2.75.0 | Chạy Docker Compose trên localhost. Hai tài khoản QA thường đều đạt `preflight --cvat on` với 29 kiểm tra, 0 FAIL, 0 WARN. Mỗi gói tạo đủ 8 task. |
| Chạy lại tạo task | Khi chạy đồng thời, một lượt gặp HTTP 429, lượt còn lại timeout lúc kiểm frame. Thử lại tuần tự thì cả hai dùng đúng task ID cũ. |
| Xuất và kiểm nhãn | Đưa nhãn mô phỏng vào CVAT, xuất 6 ZIP lượt đầu, 6 ZIP sau sửa và 2 ZIP overlap cho mỗi bài. Làm sạch metadata tài khoản rồi chạy `normalize`, `check`, `compare --intersect` và `qc`. |
| Nộp và chấm | Gom bài bằng PowerShell, push vào repo Git local thử và clone lại đúng tag `day21-submission`. Cả hai bài đạt 96/96 điểm tự động, không có cờ. |
| Batch có bài lỗi | Bài hợp lệ 96/96. Bài thiếu báo cáo QC có `review`, 91/96. ZIP hỏng có `error` và không có điểm. Batch trả mã 1 và giữ các kết quả đã chấm. |

Nhãn dùng trong lượt kiểm là nhãn mô phỏng đưa vào CVAT qua API. Luồng tạo task, xử lý video và xuất nhãn chạy trên CVAT thật. Repo nhận bài là Git local.

## Kiểm lại trên Windows ngày 06/12/2026

| Phần kiểm | Kết quả |
|---|---|
| Setup PowerShell với Python 3.11.9 | Hai bản clone sạch cài thư viện từ `requirements.txt`, tạo `.env`, giải nén g03/g01 và chạy `prepare`. Mỗi gói đạt preflight offline với 0 FAIL, 0 WARN. Preflight `--cvat on` khi thiếu thông tin đăng nhập trả mã 1. |
| Test Student và tập dượt | `pytest` đạt 81 test, bỏ qua một test live. `demo rehearse --mode offline` đạt. |
| Bài nộp g03/g01 | Mỗi bài dùng 14 ZIP annotations-only mô phỏng. Chạy `normalize`, `check`, `compare`, `qc` và gom bài bằng lệnh PowerShell trong `SUBMISSION.md`. Coach clone lại tag `day21-submission` của mỗi repo mô phỏng local và chấm 96/96 điểm tự động, không có cờ. |
| Grader Coach | 28 test đạt, một test symlink bỏ qua do quyền trên Windows. Batch gồm bài hợp lệ (96/96), bài sai báo cáo QC (91/96, `review`) và ZIP hỏng (`error`). Batch trả mã 1 và giữ kết quả từng bài. |

Lượt này dùng export mô phỏng và repo nhận bài trên local. Giao diện CVAT thật và thao tác nộp trên LMS chưa được chạy.

## Unit / fixture tests

| Environment | Command | Result |
|---|---|---|
| Python 3.12.13 (conda env) | `python -m pytest -q` | **74 passed, 1 skipped** (skipped = live test; v1.2 added tests/test_acquire.py 18 + tests/test_real_media.py 6) |
| Python 3.13.5, fresh `git clone` + fresh venv from `requirements.txt` (numpy 2.5.5, opencv-python-headless 5.1.0.95, PyYAML 6.0.4, defusedxml 0.7.1, requests 2.34.2, pytest 9.2.0) | `python -m pytest -q` | **50 passed, 1 skipped** |
| Python 3.12, live CVAT | `DMS_LIVE=1 python -m pytest -q tests/test_demo_offline.py` | **4 passed** |

Covered plan cases: T01–T05, T09–T17, T20, T21, T24, T25 (offline writer + live round-trip via rehearse), T26, plus eye
aggregation table, gaze-down-not-phone, missed event, unknown-without-reason, partial status, XSS escaping, stable IDs,
extension interface, public fixture expectations. T06–T08, T18, T19, T22, T23 are bonus cases tested in the coach repo.

## Demo gates (instructor package)

| Gate | Command | Result |
|---|---|---|
| Preflight live | `python -m dms_lab demo preflight --mode live` | 35 checks, 0 FAIL, 0 WARN |
| D02 isolation (auto part) | `demo rehearse --mode live` | PASS — re-provision reused the same task IDs; only `day21-demo-*` |
| D03 round-trip | `demo rehearse --mode live` | PASS — CVAT 1.1 import → export → normalized states/events/landmarks/unknown identical |
| D05 temporal | `pytest tests/test_temporal.py` | PASS (T09–T15) |
| D06 QC live | `demo rehearse --mode live` | PASS — QC-01 `EVENT_DURATION` at 150–164 with job/frame URL; after fix: gone, no new flags |
| D06 via real UI | `scripts/ui_smoke_qc01.py` (headless Chrome, Playwright 1.65) | PASS — deep link `?frame=165`, attribute edit on keyframe, Save, export → events 150–240 confirmed, flags = expected |
| D07 reset | `demo rehearse --mode live` | PASS — dry-run unchanged, apply ×2 equivalent, foreign task refused |
| D08 offline | `demo rehearse --mode offline` | PASS (also in the fresh clone on Python 3.13) |
| D01 real media | — | BLOCKED (synthetic media only; see BLOCKERS.md B1) |
| D04 manual UI rows 1–5, D02 student accounts | — | MANUAL (BLOCKERS.md B3, B4) |

Live rehearse time: ~52–71 s. Determinism: `demo prepare` in the fresh clone (Python 3.13, OpenCV 5.1) reproduced
byte-identical snapshots and expected flags.

## Student workflow from a fresh clone (Python 3.13)

`preflight` (0 FAIL) → `prepare` on a coach group package (3 × 480 frames, CFR verified from per-frame PTS) →
`create-tasks --dry-run` → `--apply --prefix day21-g02` (6 tasks) → second `--apply` reused all tasks after media
verification → `export` → `normalize` → `check` (exit 2 with `MISSING_DRIVER` blockers on empty tasks, as designed).
Test projects were deleted afterwards.

## Real-media demo (plan v1.2, private root `../instructor_private/demo`, 2026-11-30)

No media, gold, task IDs or previews are committed; numbers below come from `reports/real_validation.json` there.

| Step / gate | Command | Result |
|---|---|---|
| Inventory over HTTP Range | `demo acquire --source driveact --list-members` | 4 archives indexed with ~13–33 KB each (no media bytes) |
| R01 acquisition | `demo acquire ... --apply` (twice) | Drive&Act activity labels (8.8 MB, whole GET) + 1 NIR video member (52.7 MB via Range from a 2.5 GB zip; 58.7 MB transferred); 2nd run = cache hits, 0 new requests; VinUni sample imported as approved_local (2759 files, 0 bytes downloaded); NITYMED/YawDD/DMD → `BLOCKED_ACCESS` (form/login); 18 mock tests (budget, Range ignored, HTML login page, unsafe zip members, expired approval, root in git) pass |
| R02 media / frame map | `demo inspect-media`, `demo prepare` | Source CFR 30 by per-frame PTS (27 319 frames), clip 480 frames (14720–15199, 16.0 s) CFR30, no resampling; pixel check of task→source mapping on 13 frames: mapped frame always the closest of k−1/k/k+1; 3 calibration stills byte-identical to source |
| R03 installed code | `verify-real --apply` | CLI help OK, FFmpeg 9.1, CVAT 2.75.1, full pytest 74 passed |
| R04 real tasks | `demo provision --apply` | `day21-demo-real-state-real-vid01` (480 frames) + `day21-demo-real-landmark-images` (11 images); media verified frame-by-frame; re-provision reused IDs |
| D02/D03/D06/D07 on real tasks | `demo rehearse --mode live` | PASS (77 s): QC-01 `EVENT_DURATION` at [216, 240] with job/frame URL; import→export identical |
| R05 gold & export | `verify-real --apply` | Technical part PASS (export of clean task == reference for states/events/landmarks/unknown, 0 flags); **PENDING_MANUAL**: reviewer sign-off of the agent-drafted reference / MediaPipe pre-labels |
| R06 seeded defect on replica | `verify-real --apply` | PASS: flags == expected (2, same root cause), negative window (talking on phone, 0–205) not flagged |
| R07 correction in real UI | `scripts/ui_smoke_qc01.py --root ...` | PASS: Playwright opens job at `?frame=241`, `phone_event` false→true, Save, export → event 216–275 confirmed, 0 flags, media hash unchanged |
| R08 repeatability + offline | `verify-real --apply` | PASS: reset ×2 equivalent with backups, rerun flags identical, offline rehearsal with in-process external-network block (0 attempts) |
| R09 teaching readiness | — | **PENDING_MANUAL** (60-min instructor rehearsal, student permission check) |

Real-media status: **PENDING_MANUAL** (not LIVE_READY). Synthetic demo regression after the v1.2 changes: `demo prepare`
byte-identical, offline and live rehearse PASS (56 s). Coach repo hidden tests: 13 passed.

## Show-style demo (2026-12-01, CVAT 2.75.1)

The demo is now shown, not annotated live. The class starts at checkpoint `review_ready` (`demo.class_start_checkpoint`);
hands-on UI work moved to student exploration E1–E7 (`STUDENT_LAB.md` §5.1).

| Check | Result |
|---|---|
| `python -m pytest -q` | 76 passed, 1 skipped (new: start checkpoint default/validation, D04 from UI show run) |
| `demo prepare` (synthetic) | byte-identical to the committed `demo/` |
| `scripts/ui_show_check.py` (synthetic) | PASS: 12 landmark + 11 state deep links show the right frame; track present; `eyes_closed_event` at 165 = false (review_ready) → true (corrected) |
| `scripts/ui_show_check.py --root ../instructor_private/demo` | PASS: 11 landmark + 8 state deep links; `phone_event` at 241 = false → true; landmark frame 8 (`real-vid01_f00288.png`) has no annotation (pre-label missed, shown as such) |
| `demo verify-real --apply` | R01–R04, R06–R08 PASS; R05, R09 PENDING_MANUAL; D04 PASS (was PENDING); D01, D02, D09 PENDING_MANUAL; overall PENDING_MANUAL |

## Real demo made class-ready (2026-12-06, CVAT 2.75.1)

| Check | Result |
|---|---|
| R05 sign-off | instructor checked task 72 at `corrected`; recorded in private `reference/review.yaml` (state_reference: approved) |
| Bug found by running the class commands on the private root | `export`/`normalize` used the student `data/manifests` (FileNotFoundError). Fixed in `load_config`: a config inside a `DEMO_ROOT` defaults `paths.manifests`/`paths.prepared` to that root; test added |
| Class command sequence (`demo/REAL_CLASS_SCRIPT.md` §2) on live CVAT | before 2 flags (EVENT_DURATION 216–240, EVENT_STATE_CONFLICT 241–275), after 0; compare 2 → 0, Rework (batch) → Release |
| `scripts/ui_smoke_qc01.py --root` / `scripts/ui_show_check.py --root` | PASS / PASS (re-run after `demo prepare`) |
| `demo verify-real --apply` | R01–R08 PASS; D01, D03–D08, D10 PASS; R09/D09, D02 PENDING_MANUAL; overall PENDING_MANUAL |
| `python -m pytest -q` | 77 passed, 1 skipped |

## Renderer moved to the coach repo (2026-12-06)

Students do not need to know how inputs are generated, and knowing the renderer lets one recover the truth from pixels.
`dms_lab/synth.py`, `demo/timelines/` and `scripts/build_fixtures.py` moved to the coach repo (`coach/synth.py`,
`coach/demo_timelines/`, `coach/build_fixtures.py`). The student repo keeps only `dms_lab/truth.py` (data structure),
a static SVG layout for the CVAT skeleton, and `tests/data/face_truths.json` (3 reference faces for unit tests).

| Check | Result |
|---|---|
| `python -m coach.demo_build` vs. previous `demo prepare` | byte-identical mp4, 12 anchors, 4 overlays, all snapshot payloads, offline fixtures, expected flags; only `clips.csv` (source = rendered mp4 + sha256) and `snapshots/index.json` (manifest hash) changed |
| `python -m coach.build_fixtures` | `fixtures/public` byte-identical |
| CVAT skeleton labels | identical (hash of `skeleton_labels`) |
| `python -m pytest -q` | 76 passed, 1 skipped (T25 moved to coach hidden tests) |
| `demo prepare`, `demo preflight --mode offline/live`, `demo rehearse --mode offline/live` | OK / 0 FAIL / PASS (live 58 s) |
| Bug fixed | `demo rehearse --mode live` reported FAIL after the show-style change because D04 was not a recognised non-blocking value; D04 is now `external` (checked by `scripts/ui_show_check.py`) |
| Student `prepare` on a generated group package (g01) | 3 clips CFR 30, 4 anchors per clip (12); a `synth:` source is refused |
| Real demo `demo prepare --root`, `rehearse --mode offline` | OK / PASS |

## Smaller group workload (2026-12-06)

Target: about 1 hour of annotation per member and 2.5–3 hours for the whole group (parallel work).
Each group now has 12 landmark images (4 per clip, all hard cases) instead of 36, and the landmark task is split into one
CVAT job per clip (`assignment.landmark_job_size`). The overlap replica covers clip c1 and its 4 images.

| Check | Result |
|---|---|
| `python -m pytest -q` | 76 passed, 1 skipped |
| `python -m dms_lab demo rehearse --mode offline` | PASS |
| Student `prepare` on regenerated g01 package | 3 clips CFR 30, 4 anchors per clip |
| Coach: hard-case coverage, same seed | 6/6 groups OK |
| Coach: hidden tests | 20 passed |
| Coach: grader on simulated submissions (g01) | good 96/96 auto, sloppy 57.93/96 |
| Coach: `provision --groups g01` dry-run | 6 tasks; landmark task 12 images, `-r2` 4 images |

Time estimates in `STUDENT_LAB.md` §3 are estimates, not measured on students.

## Real faces with ground truth: LaPa (2026-12-06)

Each landmark job now holds 3 synthetic hard cases and 1 real LaPa face (WFLW, chosen first, was withdrawn by its
authors). Real faces are graded on position only (within 0.08 × inter-ocular distance); the dataset has no per-point
visibility.

| Check | Result |
|---|---|
| `python -m pytest -q` | 76 passed, 1 skipped |
| `python -m dms_lab demo rehearse --mode offline` | PASS |
| Student `prepare` + `preflight --cvat off` on regenerated g01 package | 3 clips CFR 30, 3 anchors per clip; 3 real-face stills present; 0 FAIL |
| Coach: LaPa 106 → 50 mapping, 2,000 test faces | every ordering check 99.05–100 % |
| Coach: hard-case coverage, same seed | 6/6 groups OK |
| Coach: hidden tests | 20 passed |
| Coach: grader on simulated g01 | good 96/96 auto (real faces 150/150 points), sloppy 59.56/96 |

## Students create their own CVAT tasks (2026-12-06)

Each student forks into a private group repo, runs CVAT locally and creates the tasks of their own clip.

| What | Command | Result |
|---|---|---|
| Unit tests | `python -m pytest -q` | **80 passed, 1 skipped** (adds per-member plan, `tasks.json` merge on one host / replace on another host with a fake CVAT client, name-first clip mapping) |
| Per-member plan on the g01 package | `create-tasks --clips c1` / `--clips c1 --replica 2` / `--clips all` | c1: state + landmark task (3 synthetic + real `c1r`); r2: state + 3 synthetic images; `--clips c2 --replica 2` and `--clips c9` refused |
| Merge of exports from several machines | coach `simulate` + `normalize` on one member's zips, then on all six | one member: NOTE lists clips c2, c3 and 8 images not exported; merged folder: no note, 0 issues |
| Demo | `demo rehearse --mode offline` | PASS (offline fixture only — not a live round-trip) |
| Preflight | `preflight --cvat off` | 15 checks, 0 FAIL |

Not run: `create-tasks --clips ... --apply` against a real CVAT (dry-run only in this session).

Live check on CVAT 2.75.1 (localhost, 2026-12-06): `create-tasks --clips c1/c2/c3` and `--clips c1 --replica 2` with
`--apply` created 8 tasks and merged `tasks.json`; a re-run reused them (media verified); `export` → `normalize`
(0 issues) → `check` worked with job/frame links. Test projects deleted afterwards. Group repos are public now: only
`submission/` is committed, `data/` stays ignored.

## Self-explaining QC report (2026-12-06)

`report.html` now starts with "Cách đọc báo cáo này" (flag = review request, blocker/error/review, order of work,
review_log statuses, one root cause → several flags, link caveat) and ends with a per-rule table (meaning, what to look
at in CVAT, usual fix) for the rules present. Every rule in `RULES` has help text (unit test). Rendered from
`demo rehearse --mode offline` and checked in headless Chrome; samples in `examples/demo_offline/report_*.html`.
Tests: 81 passed, 1 skipped; demo rehearse offline PASS.

## Kiểm script làm sạch ZIP local — 07/12/2026

Windows PowerShell, Python 3.11.9 trong `.venv`. Chỉ thêm script độc lập và test, không sửa mã toolkit.

| Lệnh / kiểm tra | Kết quả |
|---|---|
| `python -m pytest -q tests/test_sanitize_exports.py` | 35 passed. ZIP/XML giả lập trong thư mục tạm: byte annotation giữ nguyên, CRC, Unicode, metadata lồng nhau, ZIP có tệp ngoài phạm vi, XML/ZIP hỏng, backup được gitignore, dry-run, apply lặp lại, lỗi ghi và giữ review log. |
| `python -m pytest -q` | Lượt mặc định Windows: 112 passed, 7 skipped, 1 failed ở test có sẵn `test_report_html_escapes` vì `read_text()` dùng cp1252 để đọc HTML UTF-8. Không sửa toolkit/test gốc. Chạy lại với `$env:PYTHONUTF8 = '1'`: **113 passed, 7 skipped**. |
| `python -m dms_lab preflight --cvat off` | 24 checks, 0 FAIL, 2 WARN: chưa có ffmpeg/ffprobe trong PATH. |
| `python -m dms_lab demo rehearse --mode offline` | PASS; chỉ chứng minh pipeline trên fixture offline. Giữ nguyên từng byte của `demo/REHEARSAL_LOG.md` vốn đã có thay đổi trước lượt này; kết quả mới nằm trong `demo/runs/` được gitignore. |
| `python scripts/sanitize_exports.py` | Dry-run toàn bộ ZIP hiện có: before 2/6, after 2/6, overlap chưa có (0/2). Cả 4 ZIP cần làm sạch metadata, CRC hợp lệ, mô phỏng làm sạch giữ nguyên toàn bộ byte XML ngoài nội dung owner/assignee trong meta. Không có lỗi ZIP/tệp ngoài phạm vi. |
| Kiểm sau dry-run | SHA256 và mtime của cả 4 ZIP giữ nguyên; review log hiện có giữ nguyên. Không chạy apply trên ZIP thật, không gọi CVAT, không commit/push. |

Backup khi người dùng chạy `--apply`: `.local/sanitize_exports/backups/`, nằm ngoài `submission/` và có quy tắc gitignore riêng. Script kiểm tra gitignore trước khi ghi, sao lưu và kiểm CRC/byte của bản gốc, kiểm ZIP đầu ra rồi thay ZIP qua atomic replace. Tên ZIP ở exports giữ nguyên; ZIP lỗi hoặc có tệp ngoài annotation bị chặn, không tự xóa nội dung. Terminal chỉ hiện mã lượt, số thứ tự ZIP, số lượng và mã lỗi, không hiện tên tài khoản/email/tên ZIP.

Sau khi làm sạch, SHA256 ZIP đổi: chạy lại normalize, check và compare từ đúng ZIP đã làm sạch vào thư mục đầu ra mới. Không ghi đè review log; reviewer cần đối chiếu lại bằng chứng. Lượt này chưa chạy các bước đó vì ZIP thật mới được dry-run. Không chạy diễn tập live vì chưa được yêu cầu.

## Tổng hợp QC nhóm 47, L2, g03 — 07/12/2026

Windows, Python 3.11.9 trong `.venv`, chế độ UTF-8. Đây là lượt tổng hợp tiếp theo sau khi nhóm đã gom đủ ZIP và tự làm sạch metadata. Không sửa ZIP hoặc mã toolkit. Snapshot QC trước tổng hợp được giữ local ở `work/qc_finalize_20261207/original_qc/`; hai log c1 được chép nguyên byte vào `submission/qc/evidence/`.

| Kiểm tra / lệnh | Kết quả thực chạy |
|---|---|
| `python scripts/sanitize_exports.py` | Dry-run: Before 6/6, After 6/6, overlap 2/2; 14 ZIP CLEAN, need_cleanup=0, errors=0. CRC hợp lệ, chỉ có annotation XML, không có media. |
| `python -m dms_lab normalize`, `check`, `compare --intersect` từ `exports/` | Đầu ra mới trong `work/qc_finalize_20261207/`: 5 CSV từng lượt và 3 báo cáo từng lượt khớp byte với bản cũ. Normalization report chỉ khác `manifest_dir` tương đối/tuyệt đối. Before 24 flag (0 blocker, 16 error, 8 review); After 4 (0/0/4); overlap 1 review. |
| Tái lập từ chính `submission/exports/`, dùng `--manifest submission/manifest` | Đạt với 14 ZIP giữ nguyên SHA256. Job 20 c3 được ánh xạ từ assignments.csv, không đổi XML/toolkit. CSV và báo cáo khớp byte; normalization report chỉ khác đường dẫn `config` và `manifest_dir`. Manifest/schema/input XML hashes khớp. |
| Agreement tái lập | 6/480 frame bất đồng = 0.0125; 150/150 landmark trong dung sai, NME=0.0043355311954098525; event TP=1, FP=0, FN=0, F1=1.0, loại 1 pending mỗi phía. Không coi là accuracy. |
| `python -m dms_lab qc --input qc/qc_input_after.yaml --before qc/qc_input_before.yaml --out qc/qc_summary.json` | Hold cả Before và After. Mẫu số state 1440/1440, landmark 600/600, event 6/5. Tử số có xác nhận hiện có: Before 0/100/1, After 0/0/0. Đây là mức lỗi đã xác nhận tối thiểu, chưa phải kết quả review ảnh đầy đủ. |
| Đối chiếu policy bằng `expected_event_attr` có sẵn | Phát hiện After c3 frame 20–43: gaze=unknown, phone_event=false, expected unknown; 24 frame, cũng tồn tại Before, không nằm trong 4 flag After. Ghi riêng ledger và B6 fail kỹ thuật; không sửa nhãn. |
| Schema và bằng chứng QC | Review log 25 ID: 4 fixed c1 giữ nguyên mọi trường đã có, 4 false_positive theo xác nhận nhóm, 17 unresolved. QC form đúng 54 dòng: 18 pass kỹ thuật, 1 fail kỹ thuật B6, 35 để trống; không tự điền reviewer/timestamp. Không đếm trùng group/missing hoặc hai flag của một event c1. |
| Kiểm nội dung bài nộp | 47 tệp thuộc allowlist nhãn/báo cáo; không ảnh, video, dữ liệu nguồn, .env, backup; không email/token literal trong text, owner/assignee trong XML đã rỗng. So hash xác nhận giữ nguyên exports, toolkit/config, manifest, báo cáo cũ và WIP rehearsal log. `submission/qc/integrity_audit.json` ghi kết quả. |
| `python -X utf8 -m pytest -q` | **119 passed, 1 skipped**; test live bỏ qua. Không đổi test/toolkit gốc. |
| `python -m dms_lab preflight --cvat off` | **24 checks, 0 FAIL, 0 WARN**. Lượt này FFmpeg/FFprobe đã có trong PATH. |
| `python -m dms_lab demo rehearse --mode offline` | **PASS**; log WIP trước đó được giữ nguyên byte, kết quả mới trong `demo/runs/` được gitignore. Đây là demo fixture, không phải quyết định QC g03 hay kiểm CVAT live. |

CVAT A 2.83.0 theo người dùng xác nhận đã kiểm preflight; đọc endpoint localhost trong lượt này không xác minh được phiên bản. B/C/D còn chờ xác nhận. Phạm vi/quyền dữ liệu chỉ kết luận theo RULES.md, ATTRIBUTION.md, README g03 và clips.csv của gói được cấp, không suy quyền ngoài lab. Danh sách cần người xử lý ở `submission/qc/pending_confirmations.md`. Chưa Release; không gọi API ghi CVAT, commit, push, tạo tag hoặc xác nhận nộp LMS.

## Rà soát phần QC còn thiếu bằng chứng — 07/12/2026

Lưu snapshot bằng chứng trước lượt này tại `work/qc_review_refinement_20261207/previous/`, ngoài submission và trong thư mục work được gitignore. Không bổ sung xác nhận con người thay B/C/D.

| Kiểm tra | Kết quả thực chạy |
|---|---|
| 35 mục QC trước đó để trống | B7 c2/c3 đạt bằng đối chiếu XML hash, event provenance, 5 CSV normalize chạy lại, guideline/toolkit và version annotation. Hai A6 c1r/c3 fail kỹ thuật do thiếu reason; 31 mục còn trống đã tách phần kiểm được bằng công cụ khỏi phần cần ảnh/video/Save. Phiếu tổng cộng 20 pass kỹ thuật, 3 fail kỹ thuật, 31 trống; không điền reviewer/timestamp. |
| Tách subcheck | `qc_form_checks.csv`: 47 subcheck kỹ thuật pass, 4 fail (2 thiếu reason, 2 UID khác mẫu) và 33 phần thủ công pending. Đây là các thành phần của 35 mục cũ và B7 c1 đối chứng, không cộng thành số mục phiếu hoặc số lỗi nhãn. Không có pass thủ công được tạo. |
| Reason/UID đọc trực tiếp từ XML và normalized data | Cả Before/After có c1r ID 0/14 và c3 f00319 songmui ID 12/13 occluded nhưng reason=none; 4 điểm mỗi lượt. Hai UID real-image c2r/c3r thiếu r so với mẫu guideline. Metadata đã được kiểm khớp XML; giữ nguyên nhãn, không suy lý do che khuất hoặc gán sai người. |
| Đếm group theo điểm | 12 ảnh × 50 điểm mỗi lượt, khóa `(image_name, point_id)` duy nhất. Before 50+50+36+4+16=156 điểm bị ảnh hưởng, After 0. Tập khóa khớp toàn bộ ledger cũ; chỉ 100 điểm có xác nhận A, 56 chờ B/C. Không cộng trùng BAD_GROUP/MISSING_POINT_ID; không cộng reason/UID vào lỗi group. |
| Phone policy | C3 frame 20–43 inclusive: đúng 24 frame Before và 24 frame After, cùng tập frame. gaze=unknown, phone_event=false, reason=blur, can_review=true; expected_event_attr yêu cầu unknown. Không cộng thành 48 vị trí hoặc 24 event. |
| Quyền dùng gói | clips.csv khớp source_id/license_id/permission_ref/allowed_purpose trong sources.yaml; đối chiếu RULES, SUBMISSION, README g03, ATTRIBUTION. Giữ permission_ok=true trong phạm vi lab; LaPa dùng học thuật/giảng dạy phi thương mại, không phát lại ảnh. Không suy quyền ngoài tài liệu hoặc giả lập lịch sử tuân thủ của nhóm. |
| Tái lập / bảo toàn | Normalize lại ba lượt trong thư mục audit mới, 5 CSV/lượt khớp byte; input XML và manifest hashes khớp. Kiểm 53 tệp submission theo allowlist và privacy; 14 ZIP sạch, nguyên SHA256; toolkit/config, manifest, báo cáo, normalized data và review log/ledger cũ giữ nguyên. Snapshot trước chỉnh QC/report còn local. |
| Chạy lại `dms_lab qc` | JSON trước/sau khớp summary đã có, cùng Hold; tử số xác nhận và mẫu số giữ nguyên. Chưa tăng numerator theo phát hiện kỹ thuật mới hoặc xác nhận chưa nhận được. |
| `python -X utf8 -m pytest -q` | **119 passed, 1 skipped**. |
| `python -m dms_lab preflight --cvat off` | **24 checks, 0 FAIL, 0 WARN**. |
| `python -m dms_lab demo rehearse --mode offline` | **PASS**, chỉ fixture offline. Giữ nguyên từng byte WIP rehearsal log. Không chạy live. |

`qc_form_audit.md`, `landmark_group_audit.csv`, `phone_policy_audit.csv`, `metadata_findings.csv`, `data_permission_audit.md` và `pending_confirmations.md` ghi kết quả/phần cần người. Đồng bộ QC/README/report trong submission, cập nhật `qc/submission_inventory.csv` với SHA256 của 53 tệp. Không sửa ZIP, toolkit, CVAT; không commit, push hoặc tạo tag.

## Cập nhật theo xác nhận B/D

Snapshot QC và tài liệu trước cập nhật được lưu local tại `work/qc_confirmations_BD_20261207/previous/`. Nguồn xác nhận là nội dung người dùng chuyển lại; không tự ghi reviewer hoặc thời gian quan sát.

| Kiểm tra / cập nhật | Kết quả |
|---|---|
| Group của B | Kiểm lại Before: f00216 ID 14–49 là 36 điểm; LaPa c2r ID 10–13 là 4 điểm. XML After mỗi ảnh có đúng 1 face + 7 skeleton cùng group (2/4). 40 khóa điểm duy nhất đã có xác nhận B. |
| Review Log | Chỉ 7 flag BAD_GROUP/MISSING_POINT_ID của B chuyển unresolved → fixed; 18 dòng còn lại giữ nguyên. Tổng 11 fixed, 4 false_positive, 10 unresolved thuộc C. C chỉ xác nhận 3 flag review After, không mở rộng sang Before/lỗi mới. |
| Ledger / QC numerator | 40 dòng point đổi confirmation thành confirmed_B, không tạo thêm dòng hoặc đếm trùng missing với group. Landmark Before 100 A + 40 B = **140/600 = 23,3333%**; còn 16 điểm C chưa xác nhận. After **0/600** có xác nhận lỗi; không hiểu là đã review đủ hay accuracy 100%. State/event giữ nguyên. |
| Phân xử D | `adjudication_c1.csv` đối chiếu 6 frame thật 188–193; closed/open → eye unknown/asymmetric thuộc UNOBSERVABLE → eyes_closed_event unknown. D xác nhận giữ reference A, overlap D=false không sửa. Agreement vẫn 6/480=0.0125. Không cộng bất đồng D vào lỗi state Before/After. |
| QC Form | Kết quả toàn mục vẫn 20 pass kỹ thuật, 3 fail kỹ thuật, 31 trống. Thêm 3 subcheck có xác nhận phạm vi hẹp: group 8 object của B ở 2 ảnh và phân xử D. Không chuyển toàn A6/visibility hoặc toàn phiếu của B thành pass. Reviewer/timestamp giữ trống. |
| Phiên bản / quyền | README: A=2.83.0; B=CVAT Community 2.74.1 theo xác nhận. C/D chưa xác nhận. Quyền dùng trong phạm vi bài lab được người dùng xác nhận đủ căn cứ, không mở rộng quyền ngoài tài liệu. |
| `python -m dms_lab qc --input qc/qc_input_after.yaml --before qc/qc_input_before.yaml --out qc/qc_summary.json` | Hold cả hai lượt; reference_ok và review_complete tiếp tục false cho toàn bộ mẫu. JSON khớp tử số 140/600 và 0/600; không ép Release. |
| Kiểm phạm vi B / toàn vẹn | Chạy checker trên work/after rồi đối chiếu phần c2/c2r: 0 flag, phù hợp thông tin B; không coi là đã đọc báo cáo riêng của B hoặc đã kiểm bằng mắt. 55 tệp submission theo allowlist, 14 ZIP sạch và nguyên SHA256; toolkit/config, manifest, normalized data, báo cáo, các ledger lỗi mới, c1 logs và agreement giữ nguyên. |
| `python -X utf8 -m pytest -q` | **119 passed, 1 skipped**. |
| `python -m dms_lab preflight --cvat off` | **24 checks, 0 FAIL, 0 WARN**. |
| `python -m dms_lab demo rehearse --mode offline` | **PASS**; chỉ fixture offline, giữ nguyên byte WIP rehearsal log. Không chạy live. |

`qc/confirmations.md` ghi nguồn/phạm vi; `qc/adjudication_c1.csv` ghi bằng chứng A/D; cập nhật đồng bộ QC/README/report và danh sách còn thiếu. Các lỗi visibility_reason, face_uid và phone_event vẫn chờ nhóm xử lý, chưa thay ZIP After, chưa chốt submission cuối. Không sửa CVAT/toolkit/ZIP; không commit, push hoặc tạo tag.

## Khôi phục sanitize ZIP After mới — 08/12/2026

Nhận bản After mới do nhóm thay: A sửa c1r ID 0/14 thành occluded/pose; B sửa UID c2r thành g03-c2r-drv. Đây là sửa nhãn do người gán thực hiện trước lượt này; công cụ chỉ làm sạch owner/assignee và kiểm dữ liệu, không sửa nhãn/CVAT. Snapshot hash và QC cũ tại `work/sanitize_recovery_20261208/`.

| Kiểm tra | Kết quả thực chạy |
|---|---|
| Chẩn đoán lỗi apply cũ | Một ZIP After cần làm sạch; backup cùng SHA256 đã tồn tại, khớp byte và CRC. Chạy chẩn đoán với chặn replace thử đạt tới bước replace; lần apply thật trên script cũ sau đó thành công trước khi sửa code. Không tái hiện được lỗi cũ; thông báo chung không đủ xác định lỗi từng xảy ra ở backup, tempfile hay replace. Không quy nguyên nhân khi chưa có bằng chứng. |
| Sửa script | Giữ nguyên layout backup theo đường dẫn ZIP + SHA256. Backup có sẵn được đọc/kiểm byte/CRC và dùng lại, không mở lại để ghi; bản ZIP cùng tên nhưng bytes mới vẫn có digest riêng. Thêm mã giai đoạn an toàn cho lỗi đường dẫn/ghi/đọc backup, tạo/ghi tempfile và replace. Không in ngoại lệ thô, email hoặc tên tài khoản; không xóa/ghi đè backup cũ. |
| `python -X utf8 -m pytest -q tests/test_sanitize_exports.py` | **40 passed**, gồm 5 regression mới: 3 phiên bản ZIP cùng tên giữ đủ backup và idempotent; reuse backup không xin quyền ghi; xung đột path; lỗi replace có mã an toàn và retry; lỗi ghi backup không lộ metadata. |
| Sanitize thực tế | Làm sạch đúng 1 ZIP Landmark After c1. Dry-run sau đó: **14 ZIP CLEAN, need_cleanup=0, errors=0**, CRC hợp lệ, chỉ annotation. So XML theo byte ngoài owner/assignee và so cây XML độc lập giữ toàn bộ task/labels/attribute/geometry/group/frame. |
| Bảo toàn nguồn | Before, Overlap, exports/c1_final, normalized/report/review log cũ và toàn bộ submission giữ nguyên hash. Cả **17 backup gốc** vẫn tồn tại, nguyên bytes; không xóa backup. |
| `exports/c1_final` / backup | 2 ZIP raw trong c1_final còn metadata cá nhân, được giữ local làm nguồn. Đã kiểm mọi tệp c1_final và backup đều gitignored, không có tệp tracked. Không copy sang submission hoặc đưa lên GitHub. |
| Normalize/check mới | Đầu ra `work/sanitize_recovery_20261208/normalized/{before,after,overlap}` và `reports/{before,after,overlap}`. After: **1440 states, 600 landmarks, 12 faces, 5 events, 0 normalization issues; 4 review, 0 error, 0 blocker**. Issue ID vẫn là 4 review cũ. Before 24 flag (0/16/8), overlap 1 review. |
| Compare mới | Agreement không đổi: 6/480 frame = 0.0125, 150/150 điểm trong dung sai, NME=0.0043355311954098525, event TP=1 FP=0 FN=0 F1=1.0. JSON mới ở thư mục audit; giữ nguyên qc/agreement.json cũ. |
| Bằng chứng sửa A/B | `qc/fix_evidence_20261208.csv` xác nhận từ ZIP sạch/normalize mới: c1r ID 0 và 14 vẫn occluded, reason=pose; c2r UID đúng g03-c2r-drv. Chưa ký reviewer hay mở rộng sang toàn phiếu. C còn 2 điểm reason thiếu (ID 12/13 f00319), UID c3r và 24 frame phone_event; chờ bản cuối. |
| `python -X utf8 -m pytest -q` | **124 passed, 1 skipped**. |
| `python -m dms_lab preflight --cvat off` | **24 checks, 0 FAIL, 0 WARN**. |
| `python -m dms_lab demo rehearse --mode offline` | **PASS**, chỉ fixture offline; giữ nguyên byte rehearsal log có WIP. Không chạy live. |

`qc/recovery_20261208.md` và `qc/recovery_integrity_20261208.json` ghi phạm vi, SHA256 và các điểm còn chờ. Lượt này không tự hợp nhất lại các QC form/input/summary của phiên cũ; giữ chúng làm bằng chứng và ghi rõ không dùng làm kết luận mới cho After đã thay. Chưa đóng gói lại submission theo yêu cầu; không commit, push hoặc tạo tag.

## Checkpoint NHOM47 — 08/12/2026

Kiểm bằng Python 3.11.9 trên Windows, PYTHONUTF8=1; toolkit/config giữ nguyên. Đây là checkpoint, chưa chốt QC cuối. Các ghi nhận cũ ở trên mô tả phiên dữ liệu tại thời điểm chạy; kết quả dưới đây dùng ZIP After mới có reason của A và UID của B.

| Kiểm tra thực chạy | Kết quả |
|---|---|
| `python -m dms_lab preflight --cvat off` | 24 checks, 0 FAIL, 0 WARN. |
| `python -m pytest -q` | **124 passed, 1 skipped**; bỏ qua test live. Gồm 40 test sanitizer, với 5 regression về backup nhiều phiên bản/reuse/lỗi I/O an toàn. |
| `python -m dms_lab demo rehearse --mode offline` | **PASS**, fixture offline; giữ nguyên byte rehearsal log có WIP. Không chạy live. |
| `python scripts/sanitize_exports.py` | **14 ZIP sạch, need_cleanup=0, errors=0**, CRC hợp lệ, không media. Không ghi source ZIP. |
| Normalize/check/compare mới từ nguồn hiện tại và public copies | After đủ 1440 states, 600 points, 12 faces, 5 events, 0 normalization issues; 4 review, 0 error/blocker. Before 24 flags (0/16/8). Không thay Before/Overlap hoặc toolkit. |
| `python submission/reproduce.py --out <thu_muc_moi>` | **PASS**: inventory/SHA256, CRC/metadata 14 ZIP, 5 CSV After, báo cáo Before/After CSV/JSON/HTML, agreement và QC. Chỉ chuẩn hóa bốn đường dẫn provenance JSON khi so; không sửa dữ liệu annotation/metric. |
| Mapping Job export c3 | Job20 → g03-c3 bằng assignments tối thiểu, đủ schema; bỏ assignments cho ra BAD_FRAME_MAP blocker. Task name/frame/labels không đổi. |
| Privacy public copies | Lược task/job ID không cần thiết và URL segment ở metadata trên bản sao; giữ Job20 cần để tái lập. So byte ngoài các trường cho phép, cây XML độc lập và toàn bộ bảng annotation đều khớp nguồn; khác task_id/hash XML provenance đã giải thích. ZIP source/backups không đổi. |
| QC / ledger | 140 điểm group Before (100 A + 40 B), thêm 2 reason c1r mới A xác nhận sửa = **142/600** điểm duy nhất. Không cộng trùng missing/group; state 0/1440, event 1/6 Before, After 0/1440, 0/600, 0/5. Tool quyết định **Hold/Hold** do reference scope gate được xét trước tỷ lệ >10%; review_complete=false. |
| QC Form / review | 20 pass kỹ thuật, 2 fail, 32 chưa chốt; reviewer/thời gian trống. Review Log 11 fixed, 4 hợp lệ, 10 unresolved. C còn reason 2 điểm, UID c3r, phone_event 24 frame và xác nhận Before; reviewer còn kiểm ảnh/video, C/D thiếu CVAT. |
| Agreement | Giữ 6/480 = 0.0125; 150/150 landmark trong dung sai, NME=0.0043355311954098525; event F1=1.0 (TP1/FP0/FN0). Không phải accuracy. |
| Kiểm Git / nội dung | Đúng fork NHOM47, main; review nội dung public gồm ZIP/HTML, không metadata cá nhân, local task ID, media, credentials, backup hoặc đường dẫn riêng. data/work/reports/qc ngoài submission, exports/c1_final và .local đều local/ignored. Chỉ stage file cụ thể; không stage WIP demo. |

Kiểm thêm Git tree chuẩn bị commit: `.gitattributes` giữ nguyên byte submission khi core.autocrlf=true. Xuất tree bằng git archive sang thư mục sạch rồi chạy reproduce.py: PASS; mọi byte submission khớp bản gốc. `git diff --check` và `git diff --cached --check` trên index kiểm thử đều đạt. Đây là kiểm tái lập trên Windows từ Git tree, không giả lập kết quả chạy Linux.

`submission/qc/requirements_audit.md` đối chiếu yêu cầu và rubric, `pending_confirmations.md` ghi phần còn chờ. Không làm bonus, không tạo/cập nhật tag day21-submission, không sửa CVAT hay truy cập gold. Trạng thái push được đối chiếu riêng sau commit.

## Chốt bộ ZIP được chọn sát hạn — 08/12/2026

Người dùng chọn State C mới + Landmark checkpoint. Landmark mới thiếu44điểm (556/600,5MISSING_POINT_ID) đã bị loại và giữlocal, không tự sửaXML. Chỉ nhận State mới, Before/Overlap và toolkit/config/manifest không đổi.

- State C mới:9frame21–29 phone false→unknown;15frame20,30–43 gaze unknown→road, reason blur→none, can_review true→false, giữphone=false. Hai keyframe explicit mới; frame44 không đổi. Hết24mismatch policy, gaze road vẫn cầnvideo, không giả review xong.
- After:1440states,600points,12faces,5events,9đoạnunknown,0normalizationissue;4review,0error/blocker. ReviewLog11fixed/1hợp lệ/13unresolved. Phiếu20pass kỹ thuật/1fail/33chưa chốt, không thêm pass/chữ ký thayreviewer.
- QC Hold/Hold; Before142/600point,0/1440state,1/6event; After0/600,0/1440,0/5. 24point mắt còn làứngviên, không cộng tửsố;9phone+15gaze thayđổi không suy thành15lỗi stateBefore hoặc24event.
- Chạy thực tế:pytest **124passed,1skipped**; preflight **24checks,0FAIL,0WARN**; rehearsaloffline **PASS**, giữbyte WIP log. Sanitizer **14clean,need_cleanup=0,errors=0**. Reproduce bảnđónggói **PASS**:inventory/CRC/metadata/normalized/reportCSV+JSON+HTML/agreement/QC.
- KiểmZIP/HTML và text public không thông tin cá nhân/credentials/privatepath/media; đốichiếuXML ngoài metadata cho phép và bảngannotation khớpnguồn. Backup/cácZIPbịloại giữ .local/ignored. Lỗi annotation,flagreview,mụcQC thiếu xácnhận được ghi riêng; không épRelease, không nộpLMS thaynhóm.

## Bổ sung xác nhận B về 15 frame gaze c3 — 08/12/2026

Người dùng xác nhận B đã kiểm đủ frame20 và30–43, gaze=road/phone=false đúng. Đã bỏ hạn chế yêu cầu kiểm lại15frame này trong README/report/form và ledger; scoped_review_confirmations.csv ghi mãB, không tự tạo ngày kiểm hoặc ký toànphiếu. Không đổi ZIP/annotation, tửsố hoặc kếtquả toànmục B6: partial472–479 vẫn chưa chốt. QC Hold/Hold, phiếu20pass kỹthuật/1fail/33chưa chốt.

Chạy lại pytest:124passed,1skipped; rehearsaloffline:PASS, giữ nguyên WIP log. Reproduce bảnđónggói:PASS. Tag day21-submission giữ nguyên, không force hoặc sửa bản đã nộp.

## Xác nhận partial c3 và CVAT C/D — 08/12/2026

Người dùng xác nhận B đã kiểm kỹ partial c3 frame472–479: hợp lệ, giữ8frame pending, không tính positive. ReviewLog11fixed/2hợp lệ/12unresolved; B6c3 có đủ đối chiếu metadata và xác nhận B về gaze/partial, chốt pass phạm vi mục này; phiếu21pass có căn cứ/1fail/32chưa chốt, không ký toànphiếu hoặc tự tạo thời gian. CVAT C/D Community2.74.1 như B, theo xác nhận trực tiếp của người dùng.

Theo yêu cầu không tiếp tục xử lý Before/Landmarkc3; giữ unresolved/hạn chế, không xóa hoặc đổi thành đúng. ZIP/annotation/normalized và tửsố không đổi. QC chạy lại Hold/Hold. Pytest124passed/1skipped; rehearsaloffline PASS, WIP log nguyênbyte; reproduce PASS. Không thay tag đã nộp.
