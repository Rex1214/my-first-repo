"""我的第一个 GitHub 仓库里的示例脚本。

运行方式：python hello.py
"""

ITEMS = [
    ("注册 GitHub 账号", True),
    ("创建第一个仓库", True),
    ("把文件传上来", True),
    ("本机 clone 下来", False),
    ("改一处内容并 push", False),
]


def progress(items):
    """返回 (已完成数量, 总数量)。"""
    return sum(1 for _, done in items if done), len(items)


def main():
    line = "=" * 34
    print(line)
    print(" my-first-repo · 学习进度")
    print(line)
    for name, done in ITEMS:
        mark = "x" if done else " "
        print(f" [{mark}] {name}")
    done, total = progress(ITEMS)
    print("-" * 34)
    print(f" 已完成 {done}/{total}，继续加油")
    print(line)


if __name__ == "__main__":
    main()
