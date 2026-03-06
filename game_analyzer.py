# -*- coding: utf-8 -*-
"""
鸿图对战平台 (红警战网) 游戏分析助手
功能：屏幕截图、界面识别、数据分析
"""

import mss
import cv2
import numpy as np
import time
from datetime import datetime
from pathlib import Path

# 保存目录
SAVE_DIR = Path(r"C:\Users\Administrator\Desktop\game_analysis")
SAVE_DIR.mkdir(exist_ok=True)

def capture_screen(region=None):
    """截取屏幕或指定区域"""
    with mss.mss() as sct:
        if region:
            monitor = {"left": region[0], "top": region[1], 
                      "width": region[2], "height": region[3]}
        else:
            monitor = sct.monitors[0]  # 整个屏幕
        screenshot = sct.grab(monitor)
        img = np.array(screenshot)
        return img

def save_screenshot(name="screenshot"):
    """保存截图"""
    img = capture_screen()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = SAVE_DIR / f"{name}_{timestamp}.png"
    cv2.imwrite(str(path), img)
    print(f"已保存：{path}")
    return path

def analyze_colors(image_path):
    """分析图片主要颜色"""
    img = cv2.imread(str(image_path))
    if img is None:
        print("无法读取图片")
        return
    
    # 转换颜色空间
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    
    # 统计颜色分布
    print(f"\n图片尺寸：{img.shape}")
    print(f"平均颜色 (BGR): {img.mean(axis=(0,1)).astype(int)}")
    
    return img

def detect_ui_elements(image_path):
    """检测界面元素"""
    img = cv2.imread(str(image_path))
    if img is None:
        return
    
    height, width = img.shape[:2]
    print(f"\n游戏分辨率：{width}x{height}")
    
    # 定义可能的 UI 区域
    regions = {
        "小地图 (右上)": (int(width*0.8), 0, int(width*0.2), int(height*0.2)),
        "建筑菜单 (右)": (int(width*0.8), int(height*0.2), int(width*0.2), int(height*0.5)),
        "资源显示 (底)": (0, int(height*0.9), int(width*0.3), int(height*0.1)),
    }
    
    print("\n=== 界面区域分析 ===")
    for name, (x, y, w, h) in regions.items():
        roi = img[y:y+h, x:x+w]
        if roi.size > 0:
            avg_color = roi.mean(axis=(0,1)).astype(int)
            print(f"{name}: 位置 ({x},{y}) 大小 {w}x{h} 平均颜色 {avg_color}")
    
    return regions

def main():
    """主函数"""
    print("=" * 60)
    print("鸿图对战平台 - 游戏分析助手")
    print("=" * 60)
    
    # 1. 截取屏幕
    print("\n[1] 截取屏幕...")
    screenshot_path = save_screenshot("game")
    
    # 2. 分析颜色
    print("\n[2] 分析颜色...")
    analyze_colors(screenshot_path)
    
    # 3. 检测界面元素
    print("\n[3] 检测界面元素...")
    detect_ui_elements(screenshot_path)
    
    print("\n" + "=" * 60)
    print("分析完成！")
    print(f"截图保存位置：{screenshot_path}")
    print("=" * 60)

if __name__ == "__main__":
    main()
