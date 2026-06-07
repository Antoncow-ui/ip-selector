#!/usr/bin/env python3
"""Generate a Markdown IP plan from selected IP Selector dimensions.

Usage:
  python3 ip_generator.py selections.json > ip_plan.md

Expected JSON keys are flexible. Minimal shape:
{
  "ip_name": "臭脸功夫女孩",
  "one_line_positioning": "一个情绪会变成武功的臭脸功夫女孩",
  "c1": "...",
  "c2": "...",
  "c3": "...",
  "c4": "...",
  "c5": ["表情包", "短视频", "潮玩"],
  "c6": ["短视频账号路径", "表情包先行路径"]
}
"""

from __future__ import annotations

import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Any


def _as_text(value: Any, default: str = "待完善") -> str:
    if value is None:
        return default
    if isinstance(value, str):
        return value.strip() or default
    if isinstance(value, list):
        return "\n".join(f"- {item}" for item in value) if value else default
    if isinstance(value, dict):
        lines: list[str] = []
        for key, item in value.items():
            lines.append(f"- {key}: {item}")
        return "\n".join(lines) if lines else default
    return str(value)


def generate_markdown(data: dict[str, Any]) -> str:
    ip_name = data.get("ip_name") or data.get("name") or "未命名IP"
    one_line = data.get("one_line_positioning") or data.get("positioning") or "待完善一句话记忆点"
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M")

    c1 = _as_text(data.get("c1") or data.get("character"))
    c2 = _as_text(data.get("c2") or data.get("worldview"))
    c3 = _as_text(data.get("c3") or data.get("personality"))
    c4 = _as_text(data.get("c4") or data.get("story"))
    c5 = _as_text(data.get("c5") or data.get("applications"))
    c6 = _as_text(data.get("c6") or data.get("business"))

    first_video = data.get("first_video") or "用一个日常小事件触发角色核心设定，制造反差冲突，并在结尾展示角色可记忆动作或口头禅。"
    mvp_steps = data.get("mvp_steps") or [
        "第1周：确定角色三视图/表情包草案/一句话定位。",
        "第2周：制作3条30-60秒短视频或3篇条漫测试内容生命力。",
        "第3周：上线低成本周边或社群共创活动验证商业兴趣。",
    ]

    checklist = [
        "C1：身份、外观、配色、标志特征至少两项",
        "C1：一句话可传播角色定位",
        "C2：一句话世界观",
        "C2：固定场景、规则、冲突、角色关联",
        "C3：1-3个性格关键词",
        "C3：性格反差与视觉传达",
        "C4：具体冲突、对手或事件",
        "C4：第一条短视频方向",
        "C5：3个以上应用场景与适配原因",
        "C6：至少1条可操作产品化路径与可行性判断",
    ]

    return f"""# {ip_name} IP最小可行方案

**生成时间**：{created_at}

## 0. 一句话记忆点

> {one_line}

---

## 1. 六维分析

### C1 人物设定：能不能一眼记住

{c1}

### C2 世界观：能不能一句话说清

{c2}

### C3 性格/IP潜力：能不能感受到性格

{c3}

### C4 叙事潜力：能不能看出故事可能性

{c4}

### C5 应用场景/IP资产：能不能看出应用场景

{c5}

### C6 商业方向/产品化：能不能判断商业方向

{c6}

---

## 2. 第一条短视频

{first_video}

---

## 3. MVP执行计划

{_as_text(mvp_steps)}

---

## 4. 作业评分自检

{_as_text(checklist)}

预估覆盖得分点：10 / 10（若每项均按最终文本补足细节）
"""


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 ip_generator.py selections.json", file=sys.stderr)
        return 2

    input_path = Path(sys.argv[1])
    with input_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    print(generate_markdown(data))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
