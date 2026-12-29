#!/usr/bin/env bash
# kling40-workflow — 官方文档快照重抓脚本（v0.9.4）
# 快照自 v0.9.1 起不入库（版权考量，2026-12-29 拍板）：本地保留，本脚本重抓官方原文。
# v0.9.4 注：新增 kling-4-0-voice-customization.md（此前无快照、SKILL §9 引用处不可复现；官方 URL 见 llms-index）→ 共 13 份，SKILL §9 快照完整性清单同步。
# v0.9.2 注：3 份不能按原样复现本地——part1 不可重抓（URL 与 full 相同）、multi-elements 须按 PART A+B 拼接、
# manual/elements 本地件：manual 已于 v0.9.3 尾以 curl 全量重抓（82883 B / 1169 行 LF，sha256 30e24d79…，重抓两次逐字节一致，覆盖线上 100%，含 §7.2/§8/§9/§10——此前 50000 字符截断缺 253 行的缺陷已修复）；
# elements 为人工整理版（重抓为纯 markdown，除尾部约 301 字符截断外内容等价、字节不全同）。见各条注释。
# 行尾注（v0.9.3）：本地 12 份快照中 llms-index / elements-api / prompt-guide-part1 为 CRLF、其余为 LF（manual 已随全量重抓转 LF），重抓件一律 LF
# —— 其中仅 llms-index 与重抓件为纯行尾差（去 BOM + CRLF→LF 归一后与线上逐字节等价），勿误判为「线上已更新」；
#    manual 截断史（已修复）：旧本地件为 web_fetch_exa 50000 字符截断抓取（覆盖线上 86.8%，缺 §7.2/§8/§9/§10 共 253 行），v0.9.3 尾全量重抓后不再存在；
#    elements-api 差异主因仍是包装层/人工整理（见上条 v0.9.2 注；其截断仅丢尾 301 字符=1.5%）；prompt-guide-part1 本地为 20000 字符截断抓取，被 skip 不产生差异。
# 用法：cd docs/official-snapshots && bash fetch.sh
# 抓取日期：2026-12-28/29；全部 URL 来自 https://klingai.com/document-api/llms.txt
# 各文件用途见 SKILL.md §9 快照索引。
set -euo pipefail

fetch() { curl -sS -o "$1" "$2" && echo "ok  $1  <-  $2"; }

# 下两份重抓：manual 已为全量版且与重抓件逐字节一致（sha256 30e24d79…，v0.9.3 尾重抓）；elements 为人工整理版（SKILL §9 已注明）。
fetch kling-4-0-manual.md                 "https://klingai.com/document-api/api/usage-guide/kling-4-0.md"
fetch kling-4-0-prompt-guide-full.md      "https://klingai.com/document-api/api/usage-guide/kling-4-0-prompt-guide.md"
# kling-4-0-prompt-guide-part1.md 不可重抓：官方 URL 与 full 相同，重抓=全文（1208 行）覆盖本地部分抓取（689 行）→ 跳过，仅历史留存；本地件本身是 web_fetch_exa 20000 字符截断抓取（尾带显式截断标记）：
echo "skip kling-4-0-prompt-guide-part1.md  (not refetchable — same URL as full; keep local copy)"
fetch kling-4-0-omni-api.md               "https://klingai.com/document-api/api/video/4-0/video-omni.md"
fetch kling-4-0-flash-omni-api.md         "https://klingai.com/document-api/api/video/4-0-flash/video-omni.md"
fetch kling-4-0-elements-api.md           "https://klingai.com/document-api/api/video/4-0/elements.md"
fetch kling-4-5-preview-text-to-video.md  "https://klingai.com/document-api/api/video/4-5-preview/text-to-video.md"
fetch kling-4-5-preview-image-to-video.md "https://klingai.com/document-api/api/video/4-5-preview/image-to-video.md"
fetch kling-4-5-preview-draft-to-video.md "https://klingai.com/document-api/api/video/4-5-preview/draft-to-video.md"
fetch kling-pricing-video.md              "https://klingai.com/document-api/pricing/base/video.md"
fetch kling-4-0-voice-customization.md    "https://klingai.com/document-api/api/video/4-0/voice-customization.md"
# kling-multi-elements-edit-api.md = PART A（create-multi-elements.md）在前 + PART B（总览 multi-elements.md）在后，与本地实物一致：
{
  printf '%s\n' '<!-- kling40-workflow official snapshot — UNTRACKED since v0.9.1 (copyright, 2026-12-29 拍板)' \
    '     refetch: bash fetch.sh (this directory)' '-->' ''
  printf '%s\n\n' '===== PART A: 多模态视频编辑 - 创建任务 (create-multi-elements.md) ====='
  curl -sS "https://klingai.com/document-api/api/video/multi-elements/create-multi-elements.md"
  printf '\n\n%s\n\n' '===== PART B: 多模态视频编辑（总览：初始化/选区/查询各页） ====='
  curl -sS "https://klingai.com/document-api/api/video/multi-elements.md"
} > kling-multi-elements-edit-api.md && echo "ok  kling-multi-elements-edit-api.md  <-  PART A(create) + PART B(overview)"
fetch llms-index.md                       "https://klingai.com/document-api/llms.txt"

echo "done — 13 files"
