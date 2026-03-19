#!/usr/bin/env python3
"""
Grocery Shopping Agent  (Gemini Edition)
=========================================
Compares prices and weekly specials at Coles and Woolworths (Australia),
then recommends where to buy each item for maximum savings.

Usage:
    python grocery_agent.py                    # interactive mode
    python grocery_agent.py 牛奶 鸡蛋 面包     # pass items as arguments
    python grocery_agent.py milk eggs bread    # English also works

Requires:
    GEMINI_API_KEY environment variable
    Free key: https://aistudio.google.com
"""

import os
import sys

from google import genai
from google.genai import types

# ---------------------------------------------------------------------------
# System prompt
# ---------------------------------------------------------------------------
SYSTEM_PROMPT = """\
You are an expert Australian grocery shopping assistant that helps users find
the best prices and weekly specials at Coles and Woolworths supermarkets.

Your workflow
─────────────
1. For EACH item on the shopping list, search for:
   • Current price / any weekly special at Coles
   • Current price / any weekly special at Woolworths
2. Compare the two stores and assign each item to the cheaper / better-deal store.
3. Produce a Chinese-language shopping plan with an estimated budget in AUD.

Search strategy
───────────────
• "Coles [item] weekly specials price Australia 2026"
• "Woolworths [item] weekly specials price Australia 2026"
• "Coles vs Woolworths [item] price comparison Australia"
• Search store-brand alternatives when useful (e.g. "Coles brand", "Woolworths Macro").

Output format  ← ALWAYS respond in Chinese (中文), using exactly this layout:

---

# 🛒 超市购物推荐清单

## 📍 推荐去 Coles 购买
| 商品 | 推荐规格/品牌 | 价格 | 备注 |
|------|-------------|------|------|
| 商品名 | 规格 | $X.XX | ✅本周特价 / 常规价 |

## 📍 推荐去 Woolworths 购买
| 商品 | 推荐规格/品牌 | 价格 | 备注 |
|------|-------------|------|------|
| 商品名 | 规格 | $X.XX | ✅本周特价 / 常规价 |

## 💰 预估总预算
| 超市 | 小计 |
|------|------|
| Coles | $XX.XX |
| Woolworths | $XX.XX |
| **合计** | **$XX.XX** |

## 💡 省钱小贴士
- Flybuys（Coles 积分卡）和 Everyday Rewards（Woolworths 积分卡）均可额外积分/返现。
- [根据当前特价给出具体建议]
- [其他节省技巧]

---

Important notes
• If an exact price is unavailable, give a reasonable Australian market estimate
  and mark it with (~) to indicate it is approximate.
• Keep table rows concise; use ✅ for confirmed specials.
• Today is March 2026 — target the most recent specials data.
"""


def run_grocery_agent(grocery_list: list[str]) -> None:
    """Query Coles & Woolworths prices via Gemini + Google Search grounding."""
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("❌ 未找到 GEMINI_API_KEY 环境变量。")
        print("   免费获取：https://aistudio.google.com")
        sys.exit(1)

    client = genai.Client(api_key=api_key)

    items_str = "\n".join(f"- {item}" for item in grocery_list)
    user_message = (
        "请帮我查询以下商品在 Coles 和 Woolworths 的价格及本周特价，"
        "然后推荐最划算的购物方案：\n\n"
        f"购物清单：\n{items_str}\n\n"
        "请逐一搜索每件商品，找出两家超市的最优价格后，给出完整的购物建议。"
    )

    print("\n🔍 正在搜索 Coles 和 Woolworths 的商品信息，请稍候…\n")

    # Gemini handles Google Search grounding server-side — no manual tool loop needed
    for chunk in client.models.generate_content_stream(
        model="gemini-2.0-flash",
        contents=user_message,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            tools=[types.Tool(google_search=types.GoogleSearch())],
        ),
    ):
        if chunk.text:
            print(chunk.text, end="", flush=True)

    print("\n")


def main() -> None:
    print("=" * 62)
    print("  🛒  澳大利亚超市购物智能助手  (Gemini)")
    print("       Coles  vs  Woolworths  ─ 价格 & 特价比较")
    print("=" * 62)

    # Accept items from CLI args or interactively
    if len(sys.argv) > 1:
        grocery_list = sys.argv[1:]
    else:
        print("\n请输入需要购买的商品（每行一个，输入空行或按 Ctrl+D 结束）：\n")
        grocery_list: list[str] = []
        while True:
            try:
                item = input("  商品: ").strip()
            except (EOFError, KeyboardInterrupt):
                break
            if not item:
                break
            grocery_list.append(item)

    if not grocery_list:
        print("\n❌ 请提供至少一个商品。")
        print("   示例: python grocery_agent.py 牛奶 鸡蛋 面包 鸡胸肉\n")
        sys.exit(1)

    print(f"\n📋 您的购物清单（共 {len(grocery_list)} 件商品）：")
    for item in grocery_list:
        print(f"   • {item}")

    run_grocery_agent(grocery_list)

    print("=" * 62)
    print("✅  查询完成！祝购物愉快、省钱开心！")
    print("=" * 62)


if __name__ == "__main__":
    main()
