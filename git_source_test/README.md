# Test DATAPLATFORM-716 (git_source)

## Các bước
1. Push nội dung `repo/` lên một repo Git (nhánh `main`).
2. Vào BE, liên kết repo đó rồi bấm **Pull**. Kiểm tra fileset đã có `HEAD` và thư mục `g<N>/`, trong đó có `jobs/` và `common/`.
3. Tạo job gồm 2 task, tham khảo `manifest/git_source_test.yml`:
   - `standalone` → `jobs/standalone.py`
   - `with_import` → `jobs/with_import.py`
4. Chạy job rồi xem log.

## Log cần thấy
- Init container: `HEAD '...': generation N`, `Downloaded X file(s)`, `Checked out branch 'main' from '.../gN'`
- Task 1: `[standalone] OK, total amount_x2 = 1050`
- Task 2: `PYTHONPATH = /opt/spark/apps/artifact/fileset/...` → `common.transform from .../common/transform.py` → `[with_import] OK`

## Case nên thử thêm
- Sửa code, push, bấm Pull lần nữa (sinh `g<N+1>`), chạy lại job **mà không deploy lại DAG**. Branch mode phải chạy code mới.
- Exact mode (tag/commit): dùng block được comment trong manifest. Pull thêm một lần nữa, job vẫn phải chạy `g<N>`.
- Đổi `code_path` sang một file không tồn tại → init container báo `PYTHON_FILE '...' not found in ...`.

## Lưu ý
Repo chỉ có trên `PYTHONPATH` của driver. Nếu UDF Python import `common`, nó sẽ lỗi trên executor (xem mục Giới hạn trong SKILL.md).
