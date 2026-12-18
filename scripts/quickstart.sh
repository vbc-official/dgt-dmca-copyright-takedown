#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="099"
SKILL_SLUG="dgt-dmca-copyright-takedown"
REPO_URL="https://github.com/vbc-official/dgt-dmca-copyright-takedown.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Vai trò của doanh nghiệp" "Doanh nghiệp là Nền tảng trung gian tiếp nhận khiếu nại hay Chủ sở hữu quyền đi khiếu nại gỡ bỏ."
  printf '  - %s: %s\n' "Đầu mối tiếp nhận bản quyền" "Email chuyên biệt, biểu mẫu trực tuyến tiếp nhận yêu cầu gỡ bỏ công khai trên website/app."
  printf '  - %s: %s\n' "Hồ sơ chứng minh quyền SHTT" "Giấy chứng nhận bản quyền/nhãn hiệu, hợp đồng chuyển nhượng/sử dụng quyền hoặc bằng chứng sáng tạo gốc."
  printf '  - %s: %s\n' "Thông tin nội dung vi phạm" "URL chính xác của bài đăng/sản phẩm/video vi phạm và mô tả điểm xâm phạm."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Quy trình Notice & Takedown và Counter-Notice chuẩn Điều 198b Luật SHTT và NĐ 17/2023/NĐ-CP."
  printf '%s\n' "2. [ ] Biểu mẫu trực tuyến / Mẫu văn bản Yêu cầu gỡ bỏ nội dung vi phạm bản quyền và Mẫu Phản đối gỡ bỏ."
  printf '%s\n' "3. [ ] Chính sách xử lý tài khoản vi phạm lặp lại (Repeat Infringer Policy) công khai trên nền tảng."
  printf '%s\n' "4. [ ] Checklist hồ sơ chứng minh để được hưởng quy chế miễn trừ trách nhiệm dịch vụ trung gian."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --playbook)
    printf 'Workflow Playbook for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. Thiết lập đầu mối và biểu mẫu tiếp nhận công khai (cho Nền tảng)"
  printf '   - %s\n' "Công bố rõ ràng kênh tiếp nhận thông báo vi phạm quyền SHTT (email chuyên trách + form trực tuyến) và thông báo thông tin đầu mối này với cơ quan quản lý nhà nước theo NĐ 17/2023/NĐ-CP."
  printf '   - %s\n' "Yêu cầu người khiếu nại cung cấp đủ: danh tính, tài liệu chứng minh chủ thể quyền, URL vi phạm cụ thể và cam kết chịu trách nhiệm về tính trung thực."
  printf '%s\n' "2. Thẩm định hình thức yêu cầu và thực hiện gỡ/ẩn tạm thời"
  printf '   - %s\n' "Kiểm tra tính đầy đủ, hợp lệ của hồ sơ yêu cầu gỡ bỏ trong vòng 24 giờ kể từ khi tiếp nhận."
  printf '   - %s\n' "Thực hiện ngăn chặn truy cập hoặc gỡ bỏ tạm thời nội dung bị khiếu nại trong thời hạn luật định (tối đa 72 giờ kể từ khi nhận đủ hồ sơ hợp lệ theo NĐ 17/2023) và thông báo cho bên đăng tải."
  printf '%s\n' "3. Xử lý Phản thông báo (Counter-Notice) từ bên đăng tải"
  printf '   - %s\n' "Nếu bên đăng tải chứng minh được quyền hợp pháp và gửi văn bản phản đối gỡ bỏ, chuyển văn bản phản đối đó cho bên khiếu nại."
  printf '   - %s\n' "Khôi phục nội dung nếu bên khiếu nại không khởi kiện ra Tòa án/Trọng tài trong thời hạn luật định (10 ngày làm việc theo quy trình NĐ 17/2023)."
  printf '%s\n' "4. Áp dụng chính sách xử lý người vi phạm tái diễn"
  printf '   - %s\n' "Ban hành cơ chế chấm dứt hoặc tạm khóa tài khoản đối với người bán/người dùng vi phạm bản quyền nhiều lần (ví dụ: quy tắc 3 lần vi phạm - Three-Strike Policy)."
  printf '   - %s\n' "Lưu trữ toàn bộ nhật ký tiếp nhận, gỡ bỏ và khôi phục để chứng minh điều kiện miễn trừ trách nhiệm trung gian."
  printf '%s\n' "5. Soạn Thông báo Takedown chuẩn (nếu là Chủ thể quyền đi khiếu nại)"
  printf '   - %s\n' "Lập vi bằng hoặc ảnh chụp màn hình URL vi phạm trước khi gửi yêu cầu."
  printf '   - %s\n' "Gửi văn bản yêu cầu gỡ bỏ kèm giấy chứng nhận bản quyền/nhãn hiệu tới đầu mối của nền tảng Việt Nam hoặc cổng DMCA của Google/Meta/Apple."
    printf '\nRules & Guardrails:\n'
  printf '  * %s\n' "Điều kiện miễn trừ trách nhiệm (Safe Harbor - Điều 198b Luật SHTT): Không biết hành vi vi phạm + Không có nghĩa vụ giám sát chủ động + Gỡ bỏ kịp thời ngay khi nhận được yêu cầu hợp lệ hoặc văn bản cơ quan nhà nước."
  printf '  * %s\n' "Mốc thời gian NĐ 17/2023/NĐ-CP: Kiểm tra hợp lệ trong 24 giờ -> Gỡ/ngăn chặn truy cập trong 72 giờ -> Chờ phản đối/khởi kiện trong 10 ngày làm việc."
  printf '  * %s\n' "Nguyên tắc chính xác URL: Yêu cầu gỡ bỏ phải chỉ rõ từng URL cụ thể; không yêu cầu gỡ toàn bộ website nếu chỉ vi phạm một đường dẫn."
    ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
