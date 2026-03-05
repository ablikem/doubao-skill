# 本地豆包 - OpenClaw 技能包

🧠 本地全能豆包，无需 API 密钥，完全离线运行！

## ✨ 功能特性

| 功能 | 说明 |
|------|------|
| 🧠 **记忆系统** | 记住用户信息，永久保存 |
| 🗣️ **语音播报** | 自动语音回复 |
| 💻 **电脑控制** | 打开记事本/计算器/浏览器等 |
| 🔔 **定时提醒** | 设置提醒，准时播报 |
| 🌐 **联网搜索** | 百度搜索天气/新闻/价格 |
| 😊 **情绪识别** | 识别用户情绪，贴心回复 |
| 🎊 **节日祝福** | 马年祝福等节日问候 |
| 💬 **上下文** | 30 轮对话历史记忆 |

## 📁 文件结构

```
doubao-skill/
├── skill.json              # OpenClaw 技能配置
├── index.js                # OpenClaw 接口
├── doubao_local_ai.py      # 豆包主程序
├── requirements.txt        # Python 依赖
└── README.md               # 说明文档
```

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install requests beautifulsoup4 pyttsx3
```

### 2. 启动服务

```bash
python doubao_local_ai.py
```

### 3. 配置 OpenClaw

在 OpenClaw 中配置技能触发词："打开豆包"

## 💬 使用示例

| 指令 | 回复 |
|------|------|
| "你好" | 你好呀！我是全能本地豆包 |
| "记住 我的名字 是 阿先生" | 记住啦：我的名字 = 阿先生 |
| "记住了什么" | 我记住了：我的名字=阿先生 |
| "打开记事本" | 已打开记事本 |
| "5 分钟后提醒我喝水" | 好的，我会在 XX:XX 提醒你 |
| "今天天气怎么样" | （百度搜索结果显示） |
| "清除记忆" | 已清空所有记忆 |

## 📝 数据文件

服务运行后会自动创建数据目录 `C:\openclaw_doubao\`：

- `input.txt` - OpenClaw 输入
- `output.txt` - 回复输出
- `history.json` - 对话历史
- `knowledge.json` - 知识库
- `reminds.json` - 提醒列表

## ⚙️ 配置说明

### 路径配置

在 `doubao_local_ai.py` 中修改：

```python
INPUT_FILE  = r"C:\openclaw_doubao\input.txt"
OUTPUT_FILE = r"C:\openclaw_doubao\output.txt"
```

### 语音配置

```python
tts_engine.setProperty('rate', 180)  # 语速
```

## 🛠️ 技术栈

- Python 3.11+
- requests (HTTP 请求)
- beautifulsoup4 (网页解析)
- pyttsx3 (语音播报)
- OpenClaw (技能平台)

## 📄 许可证

MIT License

## 👨‍💻 作者

阿先生

## 🙏 致谢

感谢 OpenClaw 团队提供的技能平台！
