import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
