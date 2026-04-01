# Voice AI - OpenAI TTS Demo

基于 OpenAI `gpt-4o-mini-tts` 模型的中文文字转语音脚本，支持声音风格控制。

## 安装

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 配置

创建 `.env` 文件，填入你的 OpenAI API Key：

```
OPENAI_API_KEY=sk-xxx
```

## 使用

```bash
# 基本用法
python tts.py "你好，世界"

# 生成后自动播放（macOS）
python tts.py "你好呀，今天过得怎么样？" --play

# 指定声音
python tts.py "你好" --voice shimmer

# 指定输出文件
python tts.py "你好" -o hello.mp3
```

## 可选声音

`alloy` | `ash` | `coral` | `echo` | `fable` | `onyx` | `nova`(默认) | `sage` | `shimmer`
