"""
OpenAI TTS 文字转语音测试脚本（支持声音风格控制）
用法:
  python tts.py "你好，世界"
  python tts.py "你好" --play
  python tts.py "你好" --voice coral --play
"""

import argparse
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

VOICE_STYLE = """
你是一个年轻女性，年龄感18～22岁。
音高：中高，不刺耳。
语速：略慢于正常语速（0.9～0.95倍速感）。
情绪底色：平静、轻柔、略带亲近感。
说话方式：句尾不硬，停顿自然，像是在和朋友轻声聊天。
禁止：机械朗读感、过于成熟、过于元气、过甜、过夹。
"""


def text_to_speech(text: str, voice: str = "nova", output: str = "output.mp3") -> str:
    client = OpenAI()

    print(f"文本: {text}")
    print(f"语音: {voice}")
    print("正在生成...")

    response = client.audio.speech.create(
        model="gpt-4o-mini-tts",
        voice=voice,
        input=text,
        instructions=VOICE_STYLE,
    )

    response.stream_to_file(output)
    size_kb = Path(output).stat().st_size / 1024
    print(f"已保存: {output} ({size_kb:.1f} KB)")
    return output


def play_audio(file_path: str):
    import subprocess
    subprocess.run(["afplay", file_path])


def main():
    parser = argparse.ArgumentParser(description="OpenAI TTS 文字转语音")
    parser.add_argument("text", help="要转换的文字")
    parser.add_argument("--voice", default="nova",
                        choices=["alloy", "ash", "coral", "echo", "fable", "onyx", "nova", "sage", "shimmer"],
                        help="语音类型 (默认: nova)")
    parser.add_argument("--output", "-o", default="output.mp3", help="输出文件路径")
    parser.add_argument("--play", "-p", action="store_true", help="生成后自动播放")

    args = parser.parse_args()
    output = text_to_speech(args.text, args.voice, args.output)

    if args.play:
        print("播放中...")
        play_audio(output)


if __name__ == "__main__":
    main()
