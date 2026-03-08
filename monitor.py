#!/usr/bin/env python3
"""
B站UP主视频监控脚本
每天定时检查更新，自动转写新视频
"""

import os
import sys
import json
import yaml
import subprocess
from datetime import datetime

# 配置路径
CONFIG_FILE = os.path.join(os.path.dirname(__file__), "config.yaml")
B_STATION_DIR = "/Users/oc/Desktop/B station"

def load_config():
    """加载配置"""
    with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

def save_config(config):
    """保存配置"""
    with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
        yaml.dump(config, f, allow_unicode=True)

def get_latest_video(space_id):
    """获取UP主最新视频BV号"""
    from playwright.sync_api import sync_playwright
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        url = f"https://space.bilibili.com/{space_id}/video"
        page.goto(url)
        page.wait_for_timeout(5000)
        
        links = page.evaluate('''
            () => {
                const as = Array.from(document.querySelectorAll('a'));
                return as.filter(a => a.href && a.href.match(/BV[A-Za-z0-9]+/))
                         .map(a => a.href)[0];
            }
        ''')
        
        browser.close()
        
        if links:
            # 提取BV号
            import re
            match = re.search(r'BV[A-Za-z0-9]+', links)
            if match:
                return match.group()
    return None

def transcribe_video(bv_id, up_name):
    """转写视频"""
    print(f"开始转写: {bv_id}")
    
    # 切换到B站目录
    os.chdir(B_STATION_DIR)
    
    # 运行转写
    result = subprocess.run(
        ["python3", "main.py"],
        input=bv_id + "\n",
        capture_output=True,
        text=True,
        timeout=600
    )
    
    print(result.stdout)
    if result.returncode != 0:
        print(f"转写失败: {result.stderr}")
        return False
    
    return True

def generate_notes(bv_id, up_name):
    """生成笔记"""
    # 读取转写文件
    transcript_file = f"{B_STATION_DIR}/outputs/{bv_id}.txt"
    
    if not os.path.exists(transcript_file):
        print(f"转写文件不存在: {transcript_file}")
        return
    
    with open(transcript_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 生成笔记
    notes = f"""# {bv_id} 笔记

## UP主: {up_name}
## 日期: {datetime.now().strftime('%Y-%m-%d')}

---

## 核心逻辑/观点



## 期权交易策略



## 触发条件



## 执行方法



## 期权方向
- □ 买认购期权 (Buy Call)
- □ 卖认购期权 (Sell Call)
- □ 买认沽期权 (Buy Put)
- □ 卖认沽期权 (Sell Put)

---

## 原文摘录

{content[:2000]}...

"""
    
    # 保存笔记
    output_dir = f"{B_STATION_DIR}/转写/{up_name}"
    os.makedirs(output_dir, exist_ok=True)
    
    notes_file = f"{output_dir}/{bv_id}_笔记.md"
    with open(notes_file, 'w', encoding='utf-8') as f:
        f.write(notes)
    
    print(f"笔记已保存: {notes_file}")

def check_updates():
    """检查更新"""
    print(f"\n{'='*50}")
    print(f"检查更新: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*50}\n")
    
    config = load_config()
    
    for up in config['upmen']:
        name = up['name']
        space_id = up['space_id']
        last_processed = up.get('last_processed', '')
        
        print(f"\n检查UP主: {name}")
        print(f"Space: {space_id}")
        print(f"上次处理: {last_processed}")
        
        # 获取最新视频
        latest = get_latest_video(space_id)
        print(f"最新视频: {latest}")
        
        if latest and latest != last_processed:
            print(f"发现新视频! 开始转写...")
            
            # 转写
            if transcribe_video(latest, name):
                # 生成笔记
                generate_notes(latest, name)
                
                # 更新配置
                up['last_processed'] = latest
                save_config(config)
                print(f"完成! 已更新last_processed为: {latest}")
        else:
            print("没有新视频")

if __name__ == "__main__":
    check_updates()
