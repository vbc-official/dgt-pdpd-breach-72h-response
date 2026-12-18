#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="086"
SKILL_SLUG="dgt-pdpd-breach-72h-response"
REPO_URL="https://github.com/vbc-official/dgt-pdpd-breach-72h-response.git"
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
  printf '  - %s: %s\n' "Thông tin sự cố ban đầu" "Thời điểm phát hiện, hệ thống bị ảnh hưởng, vectơ tấn công hoặc nguyên nhân rò rỉ."
  printf '  - %s: %s\n' "Phạm vi dữ liệu bị lộ" "Số lượng bản ghi ước tính, loại dữ liệu (tên, SĐT, email, CCCD, thẻ thanh toán, mật khẩu, dữ liệu nhạy cảm)."
  printf '  - %s: %s\n' "Đội phản ứng nhanh (IRT)" "Danh sách liên hệ khẩn cấp gồm DPO, CTO/IT Security, Pháp chế, Truyền thông và Lãnh đạo."
  printf '  - %s: %s\n' "Log kỹ thuật & bằng chứng" "Nhật ký truy cập, địa chỉ IP bất thường, ảnh chụp bằng chứng cần bảo toàn cho điều tra."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Quy trình ứng cứu sự cố lộ lọt dữ liệu cá nhân (Data Breach Playbook) kèm sơ đồ phân công 72 giờ."
  printf '%s\n' "2. [ ] Mẫu Thông báo sự cố vi phạm dữ liệu cá nhân gửi Cục A05 (bản sơ bộ và bản đầy đủ)."
  printf '%s\n' "3. [ ] Mẫu thông báo cảnh báo và hướng dẫn an toàn gửi tới khách hàng/nhân sự bị ảnh hưởng."
  printf '%s\n' "4. [ ] Biên bản đánh giá nguyên nhân gốc rễ (RCA) và nhật ký khắc phục hậu sự cố."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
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
