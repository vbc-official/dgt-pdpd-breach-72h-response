#!/usr/bin/env python3
"""Python runner and input validator for dgt-pdpd-breach-72h-response."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "086",
  "slug": "dgt-pdpd-breach-72h-response",
  "title": "Quy trình ứng cứu sự cố lộ lọt dữ liệu cá nhân và thông báo 72h cho A05",
  "description": "Xây dựng kịch bản ứng cứu sự cố an ninh mạng gây lộ lọt dữ liệu cá nhân, đánh giá mức độ ảnh hưởng, cô lập lỗ hổng và lập thông báo gửi Cục A05 (Bộ Công an) trong thời hạn vàng 72 giờ.",
  "category": "TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Thông tin sự cố ban đầu",
      "detail": "Thời điểm phát hiện, hệ thống bị ảnh hưởng, vectơ tấn công hoặc nguyên nhân rò rỉ."
    },
    {
      "field": "Phạm vi dữ liệu bị lộ",
      "detail": "Số lượng bản ghi ước tính, loại dữ liệu (tên, SĐT, email, CCCD, thẻ thanh toán, mật khẩu, dữ liệu nhạy cảm)."
    },
    {
      "field": "Đội phản ứng nhanh (IRT)",
      "detail": "Danh sách liên hệ khẩn cấp gồm DPO, CTO/IT Security, Pháp chế, Truyền thông và Lãnh đạo."
    },
    {
      "field": "Log kỹ thuật & bằng chứng",
      "detail": "Nhật ký truy cập, địa chỉ IP bất thường, ảnh chụp bằng chứng cần bảo toàn cho điều tra."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Phát hiện, kích hoạt đội ứng cứu và cô lập sự cố (0-4 giờ)",
      "actions": [
        "Cô lập máy chủ/tài khoản bị xâm nhập, thu hồi token/API key bị lộ và vá lỗ hổng ngay lập tức để ngăn rò rỉ tiếp diễn.",
        "Bảo toàn bằng chứng số (snapshot đĩa, lưu log truy cập) trước khi khởi động lại hệ thống."
      ]
    },
    {
      "stepTitle": "Đánh giá phạm vi và phân loại mức độ nghiêm trọng (4-24 giờ)",
      "actions": [
        "Xác định chính xác tập dữ liệu bị lộ là dữ liệu đã mã hóa hay văn bản thuần (plaintext), có chứa dữ liệu nhạy cảm không.",
        "Đánh giá nguy cơ gây hại cho chủ thể dữ liệu (lừa đảo tài chính, chiếm đoạt danh tính, lộ bí mật đời tư)."
      ]
    },
    {
      "stepTitle": "Lập và gửi Thông báo sự cố cho Cục A05 (trong vòng 72 giờ)",
      "actions": [
        "Soạn Thông báo vi phạm theo mẫu quy định: mô tả tính chất sự cố, thời gian, loại và số lượng dữ liệu, biện pháp đã áp dụng và đầu mối DPO.",
        "Gửi thông báo tới Cục A05 đúng hạn 72 giờ; nếu chưa điều tra xong toàn bộ, nộp thông báo sơ bộ trước và cập nhật bổ sung theo từng đợt."
      ]
    },
    {
      "stepTitle": "Thông báo cho chủ thể dữ liệu và bên liên quan",
      "actions": [
        "Gửi cảnh báo trực tiếp tới người dùng bị ảnh hưởng (nếu rủi ro cao), hướng dẫn đổi mật khẩu và cảnh giác chiêu trò lừa đảo giả mạo.",
        "Phối hợp với bên xử lý dữ liệu hoặc đối tác liên quan để đồng bộ biện pháp khắc phục."
      ]
    },
    {
      "stepTitle": "Khắc phục triệt để và rút kinh nghiệm (Post-mortem)",
      "actions": [
        "Hoàn tất báo cáo nguyên nhân gốc rễ (RCA), nâng cấp kiểm soát bảo mật và cập nhật lại Hồ sơ DPIA.",
        "Lưu trữ toàn bộ hồ sơ xử lý sự cố và bằng chứng đã thông báo đúng hạn 72 giờ."
      ]
    }
  ],
  "rules": [
    "Mốc thời gian 72 giờ: Tính từ thời điểm tổ chức phát hiện ra sự cố vi phạm dữ liệu cá nhân cho đến khi gửi thông báo tới Cục A05.",
    "Quy tắc thông báo từng phần: Không được chờ điều tra xong 100% mới báo cáo nếu việc chờ đợi làm quá hạn 72 giờ; phải gửi báo cáo sơ bộ kèm lý do và bổ sung sau.",
    "Nguyên tắc bảo toàn chứng cứ: Tuyệt đối không xóa log hệ thống trong quá trình xử lý sự cố."
  ],
  "pitfalls": [
    "Cố tình giấu nhẹm sự cố hoặc trì hoãn báo cáo quá 72 giờ làm tăng nặng mức xử phạt hành chính và mất uy tín nghiêm trọng.",
    "Xóa sạch máy chủ hoặc cài lại hệ thống ngay lập tức làm mất hết dấu vết điều tra nguyên nhân gốc rễ.",
    "Thông báo cho khách hàng bằng ngôn ngữ mơ hồ, không hướng dẫn hành động tự bảo vệ cụ thể."
  ],
  "checklist": [
    "Quy trình ứng cứu sự cố lộ lọt dữ liệu cá nhân (Data Breach Playbook) kèm sơ đồ phân công 72 giờ.",
    "Mẫu Thông báo sự cố vi phạm dữ liệu cá nhân gửi Cục A05 (bản sơ bộ và bản đầy đủ).",
    "Mẫu thông báo cảnh báo và hướng dẫn an toàn gửi tới khách hàng/nhân sự bị ảnh hưởng.",
    "Biên bản đánh giá nguyên nhân gốc rễ (RCA) và nhật ký khắc phục hậu sự cố."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
