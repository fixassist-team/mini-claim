# mini-claim

Repo Python nhỏ mô phỏng xử lý hồ sơ bồi thường bảo hiểm sức khoẻ, dùng làm **benchmark proxy** cho
[FixAssist](https://github.com/fixassist-team/fixassist). Không chứa code hay dữ liệu thật.
Spec: `docs/mini_claim_spec.md` trong repo fixassist.

- `main` = commit `base` (tag `base`): code đúng + test cơ bản.
- Mỗi bug một nhánh `bug/<id>` tách từ `base`: commit **B** (cài lỗi) rồi commit **G** (sửa).
  SHA của B và G nằm trong `benchmark_proxy/bugs/<id>/bug.json` của repo fixassist.
- Test phát hiện lỗi (`test_g.py`) **không** nằm ở đây, chỉ có trong repo fixassist.

```bash
python -m pytest -q        # Python >= 3.10, chỉ cần pytest
```
