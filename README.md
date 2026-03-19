# grocery-bot 🛒

澳大利亚超市购物智能助手，自动查询 **Coles** 和 **Woolworths** 的实时价格及本周特价，推荐最划算的购物方案并给出预估预算。

## 功能

- 🔍 实时网络搜索两家超市的商品价格与本周特价
- 📊 逐件比较，自动推荐去哪家店购买
- 💰 生成分店购物清单 + 预估总预算
- 💡 提供积分卡（Flybuys / Everyday Rewards）等省钱建议

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置 API Key（免费）

前往 [Google AI Studio](https://aistudio.google.com) 免费获取 Key，无需绑定信用卡。

```bash
export GEMINI_API_KEY="your-api-key-here"
```

### 3. 运行

**交互模式**（逐行输入商品，空行结束）：
```bash
python grocery_agent.py
```

**命令行参数模式**：
```bash
python grocery_agent.py 牛奶 鸡蛋 面包 鸡胸肉 苹果
python grocery_agent.py milk eggs bread chicken breast apples
```

## 示例输出

```
============================================================
  🛒  澳大利亚超市购物智能助手
       Coles  vs  Woolworths  ─ 价格 & 特价比较
============================================================

📋 您的购物清单（共 5 件商品）：
   • 牛奶
   • 鸡蛋
   • 面包
   • 鸡胸肉
   • 苹果

🔍 正在搜索 Coles 和 Woolworths 的商品信息，请稍候…

  🌐 网络搜索 #1…
  🌐 网络搜索 #2…
  ...

# 🛒 超市购物推荐清单

## 📍 推荐去 Coles 购买
| 商品 | 推荐规格/品牌 | 价格 | 备注 |
|------|-------------|------|------|
| 牛奶 | Coles Full Cream 2L | $2.90 | ✅本周特价 |
| 鸡蛋 | Coles Free Range 12pk | $5.50 | 常规价 |

## 📍 推荐去 Woolworths 购买
| 商品 | 推荐规格/品牌 | 价格 | 备注 |
|------|-------------|------|------|
| 面包 | Wonder White 700g | $3.50 | ✅本周特价 |
| 鸡胸肉 | Woolworths RSPCA 1kg | $9.00 | ✅本周特价 |
| 苹果 | Pink Lady 1kg | $4.90 | 常规价 |

## 💰 预估总预算
| 超市 | 小计 |
|------|------|
| Coles | $8.40 |
| Woolworths | $17.40 |
| **合计** | **$25.80** |
```

## 技术说明

- 使用 **Gemini 2.0 Flash** 模型（**免费**，无需信用卡）
- 通过内置 **Google Search Grounding** 工具实时抓取超市网站和特价目录
- 流式输出，边搜索边显示结果
