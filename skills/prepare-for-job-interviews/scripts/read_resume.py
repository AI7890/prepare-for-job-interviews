#!/usr/bin/env python3
"""只读提取 Word 正文，包括表格。输出文档顺序的段落号，不推断页码或版式。"""
import argparse
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import BadZipFile, ZipFile

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
MC = "{http://schemas.openxmlformats.org/markup-compatibility/2006}"
MAX_XML = 16 * 1024 * 1024
EMAIL = re.compile(r"[\w.+-]+@[\w.-]+\.\w+", re.ASCII)
MOBILE = re.compile(r"(?<!\d)(?:(?:\+?86)[ -]?)?1[3-9]\d[ -]?\d{4}[ -]?\d{4}(?!\d)")
URL = re.compile(r"(?:https?://|www\.)[^\s，。；、）]+", re.I)
HANDLE = re.compile(r"((?:微信(?:号)?|WeChat|QQ)\s*[：:]\s*)[\w.-]+", re.I | re.ASCII)


def mask(text):
    text = EMAIL.sub("[邮箱]", text)
    text = MOBILE.sub("[手机]", text)
    text = URL.sub("[网址]", text)
    return HANDLE.sub(r"\1[账号]", text)


def paragraphs(root):
    # 只读当前正文。保留新增内容，跳过删除内容，不同时读取兼容性副本。
    stack = []
    lines = []

    def visit(node):
        tag = node.tag
        if tag in (W + "del", W + "moveFrom"):
            return
        if tag == MC + "AlternateContent":
            branch = node.find(MC + "Choice")
            if branch is None:
                branch = node.find(MC + "Fallback")
            if branch is not None:
                visit(branch)
            return
        if tag == W + "p":
            stack.append([])
            lines.append(stack[-1])
        if stack:
            if tag == W + "t":
                stack[-1].append(node.text or "")
            elif tag in (W + "tab", W + "br", W + "cr"):
                stack[-1].append("\t" if tag == W + "tab" else " ")
            elif tag == W + "noBreakHyphen":
                stack[-1].append("‑")
        for child in node:
            visit(child)
        if tag == W + "p":
            stack.pop()

    visit(root)
    for index, parts in enumerate(lines, start=1):
        line = "".join(parts).strip()
        if line:
            yield index, line


def read_text(path):
    with ZipFile(path) as document:
        entry = document.getinfo("word/document.xml")
        if entry.file_size > MAX_XML:
            raise ValueError("文档正文过大，请改用文档阅读工具。")
        root = ET.fromstring(document.read(entry))
    body = root.find(W + "body")
    if body is None:
        raise ValueError("无法识别 Word 正文，请改用文档阅读工具。")
    return list(paragraphs(body))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="指定本地 .docx 简历")
    args = parser.parse_args()
    path = args.file.expanduser()
    if path.suffix.lower() != ".docx":
        parser.error("仅支持 .docx。PDF、图片请使用相应阅读工具。")
    try:
        rows = read_text(path)
    except (OSError, BadZipFile, KeyError, ET.ParseError, ValueError, RuntimeError) as exc:
        print(f"无法提取 {path.name} 正文。{exc}", file=sys.stderr)
        return 1
    if not rows:
        print("未提取到正文。请检查图片、扫描件、页眉和文本框。", file=sys.stderr)
        return 1
    for index, text in rows:
        print(f"P{index:03d}\t{mask(text)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
