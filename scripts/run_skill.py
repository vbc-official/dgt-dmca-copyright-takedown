#!/usr/bin/env python3
"""Python runner and input validator for dgt-dmca-copyright-takedown."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "099",
  "slug": "dgt-dmca-copyright-takedown",
  "title": "Quy trình tiếp nhận thông báo và gỡ bỏ nội dung vi phạm bản quyền số",
  "description": "Xây dựng quy trình tiếp nhận yêu cầu gỡ bỏ (Notice & Takedown), phản thông báo (Counter-Notice) và cơ chế miễn trừ trách nhiệm pháp lý cho doanh nghiệp cung cấp dịch vụ trung gian (Hosting, Cloud, Sàn TMĐT, Mạng xã hội) theo Luật Sở hữu trí tuệ.",
  "category": "TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Vai trò của doanh nghiệp",
      "detail": "Doanh nghiệp là Nền tảng trung gian tiếp nhận khiếu nại hay Chủ sở hữu quyền đi khiếu nại gỡ bỏ."
    },
    {
      "field": "Đầu mối tiếp nhận bản quyền",
      "detail": "Email chuyên biệt, biểu mẫu trực tuyến tiếp nhận yêu cầu gỡ bỏ công khai trên website/app."
    },
    {
      "field": "Hồ sơ chứng minh quyền SHTT",
      "detail": "Giấy chứng nhận bản quyền/nhãn hiệu, hợp đồng chuyển nhượng/sử dụng quyền hoặc bằng chứng sáng tạo gốc."
    },
    {
      "field": "Thông tin nội dung vi phạm",
      "detail": "URL chính xác của bài đăng/sản phẩm/video vi phạm và mô tả điểm xâm phạm."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Thiết lập đầu mối và biểu mẫu tiếp nhận công khai (cho Nền tảng)",
      "actions": [
        "Công bố rõ ràng kênh tiếp nhận thông báo vi phạm quyền SHTT (email chuyên trách + form trực tuyến) và thông báo thông tin đầu mối này với cơ quan quản lý nhà nước theo NĐ 17/2023/NĐ-CP.",
        "Yêu cầu người khiếu nại cung cấp đủ: danh tính, tài liệu chứng minh chủ thể quyền, URL vi phạm cụ thể và cam kết chịu trách nhiệm về tính trung thực."
      ]
    },
    {
      "stepTitle": "Thẩm định hình thức yêu cầu và thực hiện gỡ/ẩn tạm thời",
      "actions": [
        "Kiểm tra tính đầy đủ, hợp lệ của hồ sơ yêu cầu gỡ bỏ trong vòng 24 giờ kể từ khi tiếp nhận.",
        "Thực hiện ngăn chặn truy cập hoặc gỡ bỏ tạm thời nội dung bị khiếu nại trong thời hạn luật định (tối đa 72 giờ kể từ khi nhận đủ hồ sơ hợp lệ theo NĐ 17/2023) và thông báo cho bên đăng tải."
      ]
    },
    {
      "stepTitle": "Xử lý Phản thông báo (Counter-Notice) từ bên đăng tải",
      "actions": [
        "Nếu bên đăng tải chứng minh được quyền hợp pháp và gửi văn bản phản đối gỡ bỏ, chuyển văn bản phản đối đó cho bên khiếu nại.",
        "Khôi phục nội dung nếu bên khiếu nại không khởi kiện ra Tòa án/Trọng tài trong thời hạn luật định (10 ngày làm việc theo quy trình NĐ 17/2023)."
      ]
    },
    {
      "stepTitle": "Áp dụng chính sách xử lý người vi phạm tái diễn",
      "actions": [
        "Ban hành cơ chế chấm dứt hoặc tạm khóa tài khoản đối với người bán/người dùng vi phạm bản quyền nhiều lần (ví dụ: quy tắc 3 lần vi phạm - Three-Strike Policy).",
        "Lưu trữ toàn bộ nhật ký tiếp nhận, gỡ bỏ và khôi phục để chứng minh điều kiện miễn trừ trách nhiệm trung gian."
      ]
    },
    {
      "stepTitle": "Soạn Thông báo Takedown chuẩn (nếu là Chủ thể quyền đi khiếu nại)",
      "actions": [
        "Lập vi bằng hoặc ảnh chụp màn hình URL vi phạm trước khi gửi yêu cầu.",
        "Gửi văn bản yêu cầu gỡ bỏ kèm giấy chứng nhận bản quyền/nhãn hiệu tới đầu mối của nền tảng Việt Nam hoặc cổng DMCA của Google/Meta/Apple."
      ]
    }
  ],
  "rules": [
    "Điều kiện miễn trừ trách nhiệm (Safe Harbor - Điều 198b Luật SHTT): Không biết hành vi vi phạm + Không có nghĩa vụ giám sát chủ động + Gỡ bỏ kịp thời ngay khi nhận được yêu cầu hợp lệ hoặc văn bản cơ quan nhà nước.",
    "Mốc thời gian NĐ 17/2023/NĐ-CP: Kiểm tra hợp lệ trong 24 giờ -> Gỡ/ngăn chặn truy cập trong 72 giờ -> Chờ phản đối/khởi kiện trong 10 ngày làm việc.",
    "Nguyên tắc chính xác URL: Yêu cầu gỡ bỏ phải chỉ rõ từng URL cụ thể; không yêu cầu gỡ toàn bộ website nếu chỉ vi phạm một đường dẫn."
  ],
  "pitfalls": [
    "Nền tảng bỏ qua email khiếu nại bản quyền của chủ sở hữu quyền dẫn đến mất quyền miễn trừ trách nhiệm và phải bồi thường liên đới.",
    "Gỡ bỏ nội dung ngay lập tức theo cảm tính mà không yêu cầu bằng chứng sở hữu quyền, tạo kẽ hở cho đối thủ chơi xấu triệt hạ gian hàng.",
    "Không thông báo cho người đăng tải khi gỡ nội dung nên không có quy trình tiếp nhận phản đối hợp pháp."
  ],
  "checklist": [
    "Quy trình Notice & Takedown và Counter-Notice chuẩn Điều 198b Luật SHTT và NĐ 17/2023/NĐ-CP.",
    "Biểu mẫu trực tuyến / Mẫu văn bản Yêu cầu gỡ bỏ nội dung vi phạm bản quyền và Mẫu Phản đối gỡ bỏ.",
    "Chính sách xử lý tài khoản vi phạm lặp lại (Repeat Infringer Policy) công khai trên nền tảng.",
    "Checklist hồ sơ chứng minh để được hưởng quy chế miễn trừ trách nhiệm dịch vụ trung gian."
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
