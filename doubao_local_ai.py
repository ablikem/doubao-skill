import time
import os
import json
import requests
import subprocess
import datetime
import winsound
import pyttsx3
from bs4 import BeautifulSoup

# ===================== 路径配置 =====================
INPUT_FILE  = r"C:\openclaw_doubao\input.txt"
OUTPUT_FILE = r"C:\openclaw_doubao\output.txt"
HISTORY_FILE = r"C:\openclaw_doubao\history.json"
KNOWLEDGE_FILE = r"C:\openclaw_doubao\knowledge.json"
REMIND_FILE = r"C:\openclaw_doubao\reminds.json"

os.makedirs(os.path.dirname(INPUT_FILE), exist_ok=True)

# ===================== 初始化语音引擎 =====================
tts_engine = pyttsx3.init()
tts_engine.setProperty('rate', 180)

# ===================== 加载记忆 =====================
chat_history = []
knowledge_base = {}
remind_list = []

def load_all():
    global chat_history, knowledge_base, remind_list
    try:
        if os.path.exists(HISTORY_FILE):
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                chat_history = json.load(f)
    except: chat_history = []
    try:
        if os.path.exists(KNOWLEDGE_FILE):
            with open(KNOWLEDGE_FILE, "r", encoding="utf-8") as f:
                knowledge_base = json.load(f)
    except: knowledge_base = {}
    try:
        if os.path.exists(REMIND_FILE):
            with open(REMIND_FILE, "r", encoding="utf-8") as f:
                remind_list = json.load(f)
    except: remind_list = []

load_all()

# ===================== 保存 =====================
def save_history():
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(chat_history, f, ensure_ascii=False, indent=2)

def save_knowledge():
    try:
        with open(KNOWLEDGE_FILE, "w", encoding="utf-8") as f:
            json.dump(knowledge_base, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"保存知识失败：{e}")

def save_reminds():
    with open(REMIND_FILE, "w", encoding="utf-8") as f:
        json.dump(remind_list, f, ensure_ascii=False, indent=2)

# ===================== 语音播报 =====================
def speak(text):
    try:
        tts_engine.say(text)
        tts_engine.runAndWait()
    except:
        pass

# ===================== 打开软件 =====================
def open_app(name):
    mapping = {
        "记事本": "notepad",
        "计算器": "calc",
        "画图": "mspaint",
        "浏览器": "start msedge",
        "此电脑": "explorer",
        "任务管理器": "taskmgr"
    }
    for key in mapping:
        if key in name:
            subprocess.Popen(mapping[key], shell=True)
            return f"已打开{key}"
    return "我暂时还不会打开这个软件哦"

# ===================== 定时提醒 =====================
def check_reminds():
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    hit = []
    for idx, r in enumerate(remind_list):
        if r.get("time") == now and not r.get("notified"):
            hit.append(r["msg"])
            remind_list[idx]["notified"] = True
            save_reminds()
    return hit

def add_remind(msg, minutes=5):
    target = datetime.datetime.now() + datetime.timedelta(minutes=minutes)
    t_str = target.strftime("%Y-%m-%d %H:%M")
    remind_list.append({"time": t_str, "msg": msg, "notified": False})
    save_reminds()
    return f"好的，我会在{t_str}提醒你：{msg}"

# ===================== 联网搜索 =====================
def web_search(query):
    try:
        url = f"https://www.baidu.com/s?wd={query}"
        headers = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
        res = requests.get(url, headers=headers, timeout=7)
        soup = BeautifulSoup(res.text, "html.parser")
        res_list = []
        for item in soup.select(".result,.c-container")[:2]:
            t = item.get_text(strip=True)
            if t and len(t) > 15:
                res_list.append(t)
        if res_list:
            return ("|".join(res_list))[:180]
        return "未找到信息"
    except:
        return "搜索失败"

# ===================== 核心 AI =====================
def doubao_reply(user_input):
    global chat_history, knowledge_base, remind_list
    msg = user_input.strip()
    lower_msg = msg.lower()
    if not msg: return "你好像没说话哦～"

    chat_history.append({"role":"user","content":msg})
    if len(chat_history) > 30: chat_history = chat_history[-30:]
    save_history()

    # 马年祝福 (优先)
    if any(i in lower_msg for i in ["马年","新年","祝福"]):
        return "马年行大运，万事顺意，平安喜乐！"

    # 自定义记忆
    if "记住" in lower_msg and "是" in lower_msg:
        try:
            key = lower_msg.split("记住")[1].split("是")[0].strip()
            val = lower_msg.split("是")[1].strip()
            knowledge_base[key] = val
            save_knowledge()
            return f"记住啦：{key} = {val}"
        except:
            return "你可以说：记住 我的名字 是 阿先生"

    # 查看记忆
    if "记住了什么" in lower_msg or "知识库" in lower_msg:
        if not knowledge_base: return "暂无记忆"
        ks = [f"{k}={v}" for k,v in list(knowledge_base.items())[:5]]
        return "我记住了：" + "|".join(ks)

    # 清除记忆
    if "清除记忆" in lower_msg or "忘记" in lower_msg:
        chat_history = []
        knowledge_base = {}
        remind_list = []
        save_history()
        save_knowledge()
        save_reminds()
        return "已清空所有记忆"

    # 打开软件
    if "打开" in lower_msg:
        return open_app(msg)

    # 定时提醒 (在搜索之前)
    if "提醒我" in lower_msg:
        return add_remind(msg.replace("提醒我","").strip(), 5)

    # 本地知识优先
    for k in knowledge_base:
        if k in lower_msg:
            return f"我记得：{knowledge_base[k]}"

    # 上下文
    if any(i in lower_msg for i in ["然后呢","为什么","怎么","所以"]):
        if len(chat_history)>=2:
            last = chat_history[-2]["content"]
            return f"你刚才说：{last}，我听着呢"

    # 情绪
    if any(i in lower_msg for i in ["烦","累","难过","不开心","生气"]):
        return "别难过，我一直都在，慢慢说。"

    # 自我介绍
    if "你是谁" in lower_msg:
        return "我是本地全能豆包，有记忆、语音、打开软件、提醒、联网搜索。"

    # 问候
    if any(i in lower_msg for i in ["你好","哈喽","嗨"]):
        return "你好呀！我是全能本地豆包。"

    # 联网搜索 (在普通对话之前)
    need_search = any(k in lower_msg for k in [
        "天气","新闻","价格","多少钱","几点","时间","今日","最新","搜索","查一下"
    ])
    if need_search:
        try: return web_search(msg)
        except: return "联网失败"

    return f"我听懂啦：{msg}，你继续说～"

# ===================== 主循环 =====================
print("=== 本地豆包 - 全能顶配版 已启动 ===")
print("功能：记忆 | 语音 | 控制电脑 | 提醒 | 搜索")
print("=" * 50)

while True:
    # 检查提醒
    reminds = check_reminds()
    for r in reminds:
        speak(r)
        print(f"[提醒] {r}")

    # 读取 OpenClaw 输入
    try:
        if os.path.exists(INPUT_FILE):
            with open(INPUT_FILE, "r", encoding="utf-8") as f:
                text = f.read().strip()
            with open(INPUT_FILE, "w", encoding="utf-8") as f:
                f.write("")
            if text:
                print(f"[输入] {text}")
                reply = doubao_reply(text)
                print(f"[回复] {reply}")
                speak(reply)  # 直接语音播报
                with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
                    f.write(reply)
    except:
        pass

    time.sleep(0.2)
