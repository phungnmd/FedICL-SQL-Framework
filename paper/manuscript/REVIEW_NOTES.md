# Việc chờ bạn quyết định

Chỉ giữ việc còn mở. Mục đã quyết thì xóa; kết quả nằm trong file liên
quan và trong `LAB_LOG.md`. Câu hỏi reviewer có thể đặt đã chuyển sang
`paper/notes/REBUTTAL_NOTES.md`.

Cập nhật: 2026-12-03.

| # | Ở đâu | Vấn đề | Đề xuất |
|---|---|---|---|
| 1 | Workflow viết v2 | Bản v1: main session đọc notes rồi nhắn fact cho writer, nên câu trong abstract, introduction, results và conclusion gần như chép từ `CLAIMS.md`; Section 3 (Method), viết từ code, thì không bị | Main session viết trực tiếp, bỏ writer agent; reviewer cold-session giữ nguyên. Nếu giữ ba phiên như hiện tại: writer tự đọc nguồn và không nhận `CLAIMS.md` (đã ghi vào `WRITING_PLAN.md`, mục 1) |
| 2 | Độ dài v2 | Ước lượng 23 đến 25 trang, tức 800 đến 1,000 USD phụ phí (15 trang đầu trong phí; mức đã chốt cho v1 là khoảng 20 trang) | Đặt trần 22 trang: prompt, settings và bảng federated setups ở lại Supplementary; cắt phần lặp của v1 (cold read ước lượng 1.5 đến 2 trang) |
| 3 | Thư cho mentor | Ba điểm outline của mentor khác method (gold SQL bắt buộc; method tăng chi phí client; có warm-up rounds), ở `MENTOR_FEEDBACK_V1.md` | Gửi trước khi viết v2 |
| 4 | Statements của CMC, khối tác giả | Funding, author contributions, availability, conflicts of interest đang là "To be completed" (`sections/90_statements_cmc.tex`); introduction nói code được release | Bạn điền |
| 5 | `references.bib` | Tác giả thứ hai của SLM-SQL (arXiv và ACL Anthology ghi khác nhau); Holm (1979) không có DOI, đang cite bằng địa chỉ JSTOR | Bạn nhìn và chốt |
| 6 | File chưa vào Git | `paper/manuscript/cold_reviews/` (10 report của v1, đã quá hạn xóa theo `WRITING_PLAN.md`), `review.md` ở gốc repo, `mentor-guideline-feedback/` (có PDF của bên thứ ba), `SERVER_RUN_GUIDE_WSL.md` | Xóa 9 report cũ trong `cold_reviews/` (findings đã vào `REBUTTAL_NOTES.md`); `review.md` và `cold_reviews/2026-12-01_referee_fable/` chưa được lọc, lọc vào `REBUTTAL_NOTES.md` rồi mới xóa; commit ba file của mentor, ignore `thamkhao/` và bài mẫu số 4 |
