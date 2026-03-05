# -*- coding: utf-8 -*-
"""
豆包技能完整测试脚本
测试所有功能并报告结果
"""

import time
import os

INPUT_FILE = r"C:\openclaw_doubao\input.txt"
OUTPUT_FILE = r"C:\openclaw_doubao\output.txt"

def send_message(msg):
    """发送消息并获取回复"""
    # 清空文件
    with open(INPUT_FILE, "w", encoding="utf-8") as f:
        f.write("")
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write("")
    
    # 写入输入
    with open(INPUT_FILE, "w", encoding="utf-8") as f:
        f.write(msg)
    
    # 等待回复
    time.sleep(2)
    
    # 读取输出
    try:
        with open(OUTPUT_FILE, "r", encoding="utf-8") as f:
            return f.read().strip()
    except:
        return "(无回复)"

def test_all():
    print("=" * 70)
    print("豆包技能 - 完整功能测试")
    print("=" * 70)
    
    tests = [
        ("问候", "你好"),
        ("自我介绍", "你是谁"),
        ("记忆 - 记住", "记住 我的名字 是 阿先生"),
        ("记忆 - 查看", "记住了什么"),
        ("记忆 - 回忆", "我的名字是什么"),
        ("打开软件", "打开记事本"),
        ("提醒", "5 分钟后提醒我喝水"),
        ("搜索", "今天天气怎么样"),
        ("情绪", "我今天很累"),
        ("马年祝福", "马年快乐"),
        ("清除记忆", "清除记忆"),
        ("普通对话", "今天心情怎么样"),
    ]
    
    results = []
    for name, msg in tests:
        print(f"\n【测试】{name}: {msg}")
        reply = send_message(msg)
        print(f"【回复】{reply}")
        results.append((name, msg, reply))
        time.sleep(1)
    
    # 总结
    print("\n" + "=" * 70)
    print("测试结果总结")
    print("=" * 70)
    for name, msg, reply in results:
        status = "✅" if reply and len(reply) > 5 else "❌"
        print(f"{status} {name}: {reply[:50]}...")

if __name__ == "__main__":
    test_all()
