#!/usr/bin/env bash
# kling40-workflow — 官方文档快照重抓脚本（v0.10.0）
# 快照自 v0.9.1 起不入库（版权考量，2026-12-29 拍板）：本地保留，本脚本重抓官方原文。
# v0.10.0 注：哈希双列 + manifest.tsv——
#   ① norm() 规范化步骤写死（与 SKILL §9 双列口径一致）：去 UTF-8 BOM / CRLF→LF / 去文件头 HTML 注释块与首部空行；
#   ② 每次运行在本目录写 manifest.tsv（本地，不入库）：file / URL / UTC 时间 / HTTP 状态 / ETag 或 Last-Modified / 字节数 / 原始 sha256 / 规范化 sha256；
#   ③ SKILL §9 快照完整性清单为「原始抓取哈希 + 规范化哈希」双列，规范化列 = 本脚本 norm() 输出的 sha256。
#   ④ 哈希不一致处置（v0.10.2 写死）：按 SKILL §9 快照索引「用途」列找出依赖该快照的 [DOC] 结论逐条复核——官方文档更新属漂移非损坏；不得仅按哈希差异静默重抓覆盖。
# v0.9.4 注：新增 kling-4-0-voice-customization.md → 共 13 份。
# v0.9.2 注：3 份不能按原样复现本地——part1 不可重抓（URL 与 full 相同）、multi-elements 须按 PART A+B 拼接、
#   manual 已于 v0.9.3 尾以 curl 全量重抓（82883 B / 1169 行 LF）；elements 为人工整理版。见各条注释。
# 行尾注（v0.9.3）：重抓件一律 LF；本地 llms-index 为 CRLF（仅与重抓件差行尾，规范化后逐字节等价）。
# 用法：cd docs/official-snapshots && bash fetch.sh
# 抓取日期：2026-12-28/29；全部 URL 来自 https://klingai.com/document-api/llms.txt
# 自审声明：本脚本无 cookie / token / 本地机路径。
# 各文件用途见 SKILL.md §9 快照索引。
set -euo pipefail

MANIFEST="manifest.tsv"
printf 'file\turl\tutc_time\thttp_status\tetag_or_last_modified\tbytes\traw_sha256\tnorm_sha256\n' > "$MANIFEST"

# 规范化（v0.10.0 写死）：① 去 UTF-8 BOM ② CRLF→LF ③ 去文件头 HTML 注释块（<!-- 至首个 --> 行）与首部空行
# 用 sed 实现（GNU sed 不给缺尾换行的文件补 \n，字节忠实；awk print 会补，故不用）
norm() {
  sed -e '1s/^\xEF\xBB\xBF//' -e 's/\r$//' \
    | sed '/./,$!d' \
    | sed '1{/^[[:space:]]*<!--/{:lc; /-->/!{N; b lc}; d}}' \
    | sed '/./,$!d'
}

# record <file> <url> <http_status> <etag_or_last_modified> —— 追加一行 manifest
record() {
  local f="$1" u="$2" st="$3" em="$4" b raw nh
  b=$(wc -c < "$f" | tr -d ' ')
  raw=$(sha256sum "$f" | cut -d' ' -f1)
  nh=$(norm < "$f" | sha256sum | cut -d' ' -f1)
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
    "$f" "$u" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$st" "$em" "$b" "$raw" "$nh" >> "$MANIFEST"
}

# fetch <outfile> <url> —— 下载 + 记录 manifest（原始哈希 + 规范化哈希双列）
fetch() {
  local out="$1" url="$2" hdr st etag lm em
  hdr=$(curl -sS -D - -o "$out" "$url")
  st=$(printf '%s\n' "$hdr" | awk 'NR==1{print $2}')
  etag=$(printf '%s\n' "$hdr" | tr -d '\r' | sed -n 's/^[Ee][Tt][Aa][Gg]:[[:space:]]*//p' | head -n 1)
  lm=$(printf '%s\n' "$hdr" | tr -d '\r' | sed -n 's/^[Ll]ast-[Mm]odified:[[:space:]]*//p' | head -n 1)
  em=${etag:-${lm:--}}
  record "$out" "$url" "$st" "$em"
  echo "ok  $out  <-  $url"
}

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
record kling-multi-elements-edit-api.md "https://klingai.com/document-api/api/video/multi-elements/create-multi-elements.md + https://klingai.com/document-api/api/video/multi-elements.md" "local-compose" "-"
fetch llms-index.md                       "https://klingai.com/document-api/llms.txt"

echo "done — 13 files; manifest written to $MANIFEST"
