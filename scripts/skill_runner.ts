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
