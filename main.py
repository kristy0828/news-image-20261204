"""make.fun 新闻图片赛参赛程序（草稿）—— 2026 年 12 月 4 日世界新闻。

按比赛要求：程序把同一张图片写到 /output/entry.png，两次运行输出
相同字节，不联网。图片本体随仓库放在 entry.png，程序只是原样复制。
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main() -> int:
    for outdir in ("/output", os.path.join(HERE, "output")):
        try:
            os.makedirs(outdir, exist_ok=True)
            shutil.copyfile(SRC, os.path.join(outdir, "entry.png"))
            print("wrote", os.path.join(outdir, "entry.png"))
            return 0
        except OSError as exc:
            print("cannot write to", outdir, exc, file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
