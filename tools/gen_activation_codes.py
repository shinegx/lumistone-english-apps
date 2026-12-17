#!/usr/bin/env python3
"""生成 LumiStone 课程激活码。

用法: python3 gen_activation_codes.py <书目 sm2|sm3|re2|ref> <数量>
输出: 激活码清单（发给家长）+ activation_codes_<书目>.json（导入腾讯云
      CloudBase 数据库 activation_codes 集合，每行一条 JSON）。
"""
import json
import secrets
import sys

BOOKS = {"sm2", "sm3", "re2", "ref"}
ALPHABET = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"  # 去掉易混淆字符


def make_code() -> str:
    part = lambda: "".join(secrets.choice(ALPHABET) for _ in range(4))
    return f"LUMI-{part()}-{part()}"


def main() -> None:
    if len(sys.argv) != 3 or sys.argv[1] not in BOOKS:
        print(__doc__)
        sys.exit(1)
    book, count = sys.argv[1], int(sys.argv[2])
    codes = [make_code() for _ in range(count)]
    path = f"activation_codes_{book}.json"
    with open(path, "w", encoding="utf-8") as f:
        for code in codes:
            f.write(json.dumps({"code": code, "book": book, "usedBy": None},
                               ensure_ascii=False) + "\n")
    print(f"已生成 {count} 个 {book} 激活码，导入文件: {path}")
    for code in codes:
        print(code)


if __name__ == "__main__":
    main()
