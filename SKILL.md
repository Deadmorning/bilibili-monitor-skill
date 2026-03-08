# bilibili-monitor

B站UP主视频监控 + 自动转写技能

## 功能

1. **监控UP主更新** - 定时检查B站UP主是否有新视频
2. **自动下载音频** - 使用yt-dlp下载视频音频
3. **Whisper转写** - 将音频转为文字稿
4. **生成笔记** - 提取交易要点，生成结构化笔记

## 依赖

- yt-dlp
- ffmpeg
- python3
- faster-whisper
- pydub
- playwright
- pyyaml

## 配置

配置文件位置: `/Users/oc/.openclaw/workspace/bilibili-monitor/config.yaml`

```yaml
upmen:
  - name: "UP主名称"
    space_id: "B站Space ID"
    dynamic_url: "动态页链接"
    last_processed: "最后一个处理的BV号"

output_dir: "/输出目录路径"
```

## 使用方法

### 1. 手动执行监控脚本

```bash
cd /Users/oc/.openclaw/workspace/bilibili-monitor
python3 monitor.py
```

### 2. 设置定时任务

定时任务已配置: 每天凌晨 1:00 执行

### 3. 手动转写视频

```bash
cd ~/Desktop/B\ station
python3 main.py
# 输入BV号
```

## 输出文件

```
输出目录/
├── 文字稿/
│   └── BV号_视频标题.txt
│
└── 笔记/
    └── BV号_笔记.md
```

## 笔记模板

```markdown
# BV号 笔记

## UP主: xxx
## 日期: xxxx-xx-xx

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

...
```

## 已监控UP主

| UP主 | Space ID | 最新已处理 |
|------|----------|-----------|
| 吕在这儿-期权 | 480887472 | BV1mhZ6BiEKj |
| Orange期权 | 456185455 | BV1VcNuzGEs1 |

## 添加新UP主

1. 搜索UP主名字，获取主页链接
2. 从URL提取space_id (如 https://space.bilibili.com/123456789 中的 123456789)
3. 编辑 config.yaml 添加新UP主信息

## 故障排除

- **下载失败**: 检查网络，或尝试添加 --cookies-from-browser 参数
- **Whisper转写慢**: 可以换用 tiny 模型 (在 speech2text.py 中修改)
- **播放失败**: 确保 ffmpeg 已安装
