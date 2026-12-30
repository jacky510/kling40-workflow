#!/usr/bin/env bash
# kling40-workflow — 官方文档快照重抓脚本（v0.13.0）
# 快照自 v0.9.1 起不入库（版权考量，2026-12-29 拍板）：本地保留，本脚本重抓官方原文。
# v0.11.0 落盘安全口径（写死）：
#   ① 下载一律到 mktemp 临时目录；curl -fSL（失败即报错、跟随重定向）+ -w 解析最终状态码
#      （manifest 的 http_status/ETag/Last-Modified 一律取**最终响应**那一跳，重定向中间跳不入账）；
#      任一下载失败 → 整体即停：不写 manifest、不产正式文件、临时目录清理后退出（exit 1）；
#   ② 禁止 curl -o 直写正式文件——正式文件只经 mv 原子替换，且仅在 --apply 显式参数下执行；
#      且 --apply 只替换 9 份抓取原样件；elements-api（人工整理版）/ multi-elements（PART A+B
#      拼接件）/ llms-index（本地形态件）三份**派生/整理件仅当本地已存在时才保留**（keep_local()，
#      v0.13.0 语义反转——保护已有人工整理成果）；本地缺失（如第三方新 clone）→ **直接写入重抓件**，
#      保证第三方也能拿齐 12 件（SKILL §9 同口径）。
#   ③ 默认模式 = 下载到临时目录 → 双哈希（原始 + 规范化）→ 与 SKILL §9 清单比对输出差异报告 →
#      **停止等人工确认**；确认无误后以 --apply 重跑（重新下载到临时目录再原子替换）；
#   ④ 清单 13 份 = **12 份可重抓 + 1 份仅本地历史留存（part1，不可重抓）**；结束按实际生成数与清单
#      计数核对；part1 本地缺失自 v0.13.0 起**降级为警告**（不再阻断 --apply）——part1 不可重抓，
#      维护者丢了也无法重抓，不得让第三方新 clone 永久卡死；12 份可重抓件齐全即算本次成功。
#   ⑤ multi-elements 组合件：PART A / PART B 分别下载、分别校验 HTTP 状态并分别记 manifest
#      （URL/状态码/ETag 或 Last-Modified），各自成功后才拼接生成第三产物；任一段失败即停。
# v0.13.0 注：第三方可用性 + TOCTOU + manifest 历史——
#   ① --apply TOCTOU 防护：--apply 与差异报告是两次运行、各自重新下载，两次下载之间站点可能已更新；
#      有上次 manifest.tsv 时逐件核对本次下载 raw sha256 == 上次记录值，不一致即中止（exit 5）不替换——
#      人工看过的是旧字节，不能拿新字节替换；无上次 manifest（首次运行/新 clone）时跳过核对并提示。
#   ② HTML 兜底检测只查文件头 512 字节（v0.11.0 为全文扫描）——API 文档含 HTML 代码示例会全文误判。
#   ③ manifest.tsv 每次落盘前把上一份按 UTC 时间戳另存历史副本（manifest.<UTC>.tsv），不覆盖历史。
#   ④ 行数计数注释订正：ROWS = 11 × fetch_new + 2 × PART + 1 组合件 = 14 行；14 − 2 = 12 通过。
# v0.10.0 注：哈希双列 + manifest.tsv——
#   ① norm() 规范化步骤写死（与 SKILL §9 双列口径一致）：去 UTF-8 BOM / CRLF→LF / 去文件头 HTML 注释块与首部空行；
#   ② 每次运行在本目录写 manifest.tsv（本地，不入库）：file / URL / UTC 时间 / HTTP 状态 / ETag 或 Last-Modified / 字节数 / 原始 sha256 / 规范化 sha256；
#   ③ SKILL §9 快照完整性清单为「原始抓取哈希 + 规范化哈希」双列，规范化列 = 本脚本 norm() 输出的 sha256。
#   ④ 哈希不一致处置（v0.10.2 写死）：按 SKILL §9 快照索引「用途」列找出依赖该快照的 [DOC] 结论逐条复核——官方文档更新属漂移非损坏；不得仅按哈希差异静默重抓覆盖（--apply 是人工看过差异报告后的显式确认，不属静默）。
# v0.9.4 注：新增 kling-4-0-voice-customization.md → 13 份 = 12 份可重抓 + 1 份仅本地历史留存（part1）。
# v0.9.2 注：3 份不能按原样复现本地——part1 不可重抓（URL 与 full 相同）、multi-elements 须按 PART A+B 拼接、
#   manual 已于 v0.9.3 尾以 curl 全量重抓（82883 B / 1169 行 LF）；elements 为人工整理版。见各条注释。
# 行尾注（v0.9.3 记述，不承诺现行形态）：重抓件一律 LF；本地 llms-index 的行尾/字节形态随抓取史与覆盖策略而定（登记那版 49816 B 曾为 CRLF），规范化（去 BOM + CRLF→LF + 去头注释块）后与线上核对。
# 用法（任意目录可执行——脚本开头 cd 自身所在目录，无需先 cd docs/official-snapshots）：
#   bash docs/official-snapshots/fetch.sh            # 默认：下载到临时目录 + 差异报告，不动原件
#   bash docs/official-snapshots/fetch.sh --apply    # 差异报告确认后：原子替换原件
# 抓取日期：2026-12-28/29；全部 URL 来自 https://klingai.com/document-api/llms.txt
# 自审声明：本脚本无 cookie / token / 本地机路径。
# 各文件用途见 SKILL.md §9 快照索引。
set -euo pipefail
cd "$(dirname "$0")"

APPLY=0
case "${1:-}" in
  "")       ;;
  --apply)  APPLY=1 ;;
  *) echo "未知参数：$1（仅支持 --apply）"; exit 2 ;;
esac

WORK=$(mktemp -d)
# 原生 Windows curl 打不开 MSYS 风格 /tmp 路径（本环境禁自动路径转换）——统一转 C:/ 风格
command -v cygpath >/dev/null 2>&1 && WORK=$(cygpath -m "$WORK")
trap 'rm -rf "$WORK"' EXIT
ROWS="$WORK/manifest.rows"          # 行先积在临时文件，全部下载成功后才落正式 manifest.tsv
REPORT="$WORK/diff-report.txt"

# 规范化（v0.10.0 写死）：① 去 UTF-8 BOM ② CRLF→LF ③ 去文件头 HTML 注释块（<!-- 至首个 --> 行）与首部空行
# 用 sed 实现（GNU sed 不给缺尾换行的文件补 \n，字节忠实；awk print 会补，故不用）
norm() {
  sed -e '1s/^\xEF\xBB\xBF//' -e 's/\r$//' \
    | sed '/./,$!d' \
    | sed '1{/^[[:space:]]*<!--/{:lc; /-->/!{N; b lc}; d}}' \
    | sed '/./,$!d'
}

# SKILL.md §9 快照完整性清单的规范化 sha256（单一真源 = SKILL §9；此处为可执行副本，改 §9 必同批改这里）
expected_norm() {
  case "$1" in
    kling-4-0-manual.md)                 echo "10058815fb593c51ca2f2af3d51a27039c445768f65d33b0e696e01a1391ddb7" ;;
    kling-4-0-prompt-guide-full.md)      echo "18821ccca04ad0cee51b31c75572740fc1f5efc364c60f760dfc2d50bfa54a63" ;;
    kling-4-0-omni-api.md)               echo "10f4be43ee849a78589cd8ae2484be5fda95e4520f59f337bac07bfa98bde69c" ;;
    kling-4-0-flash-omni-api.md)         echo "ec0e89941e22ee634bcd8d8f8efe20ccbf9eb7f86322403d022712cb253292f6" ;;
    kling-4-0-elements-api.md)           echo "03a76b308aaf3afb0ff24ccfe357b324a2cf7bc4e74de0f1144ade052549c466" ;;
    kling-4-5-preview-text-to-video.md)  echo "46253ea27a3431f4ed99875703d8801badd9f961b8670bac101d711e89937a40" ;;
    kling-4-5-preview-image-to-video.md) echo "55923fb42800f50b9981ed3ca3a1b4574821a29da147f198405c5745dcb8983b" ;;
    kling-4-5-preview-draft-to-video.md) echo "238ed07bb136501d348408a2d7029da4c340958ad9ad45ec54d3dfc76027704b" ;;
    kling-pricing-video.md)              echo "c8fd524beb579a3f6195878cbe3e68dd2b3b98b04e90ec39658c22785dcb0d7d" ;;
    kling-4-0-voice-customization.md)    echo "5ced468b2c4f87221cc6faf5720737edc1d2017a0dbbd1cbc7449fe4aa37e636" ;;
    kling-multi-elements-edit-api.md)    echo "00fe6c5eed6175b71e2557045f2fc910ba67d84d43c54d7ec073a84eeaa8f408" ;;
    llms-index.md)                       echo "da6a38c018b70594420aa4307ba2f6726f4eb4de058c354251f94d459d9b1365" ;;
    *) echo "" ;;
  esac
}

# 本地为派生件/人工整理版、重抓件预期不一致（SKILL §9 清单行内已标注原因）
is_expected_diff() {
  case "$1" in
    kling-4-0-elements-api.md|kling-multi-elements-edit-api.md) return 0 ;;
    *) return 1 ;;
  esac
}

# --apply 覆盖策略（v0.11.0 建 keep_local；v0.13.0 语义反转写死）：以下本地件为派生/整理/形态件，
# --apply **仅当本地已存在时才保留**（保护已有人工整理成果不被冲掉——已实际发生过覆盖事故）；
# 本地缺失（如第三方新 clone）→ **直接写入重抓件**——否则第三方永远得不到 elements/multi-elements/
# llms-index 三件。
keep_local() {
  case "$1" in
    kling-4-0-elements-api.md)        return 0 ;;  # 本地为人工整理版（非抓取原样）
    kling-multi-elements-edit-api.md) return 0 ;;  # 本地为 PART A+B 拼接件（含 base64 图片实数据）
    llms-index.md)                    return 0 ;;  # 本地形态件（行尾/字节随抓取史而定，规范化后与线上核对）
    *) return 1 ;;
  esac
}

# 内容体检（v0.11.0 建，v0.13.0 收窄）：klingai 对不存在的文档路径返回 HTTP 200 + SPA HTML 兜底页
# （实测 BOGUS 路径 200/77594 B HTML），curl -f 拦不住——下载件必须以 markdown/纯文本开头。
# 只查**文件头 512 字节**（v0.13.0 写死）：API 文档正文含 HTML 代码示例（如 fetch 示例片段）时
# 全文扫描会误判，头部 512 字节足以识别 SPA 兜底页（<!doctype/<html 必在文档最前）。检出按失败处理。
reject_html_fallback() {
  local name="$1" url="$2" tmp="$WORK/$1" st="$3"
  if head -c 512 "$tmp" 2>/dev/null | grep -qim1 -e '<!doctype' -e '<html'; then
    echo "FAIL  $name  <-  $url" | tee -a "$REPORT"
    echo "      HTTP $st 但返回 HTML 兜底页（非 markdown 文档，多为路径不存在/站点改版）——按失败处理：不落盘、不写 manifest" | tee -a "$REPORT"
    exit 1
  fi
}

# fetch_new <file> <url> —— 下载到临时文件（curl -fSL）→ 双哈希 → §9 比对 → 记 manifest 行
# 失败（网络错/HTTP >=400）→ 打印最终状态码并整体退出（不落盘、不写 manifest）
fetch_new() {
  local name="$1" url="$2" tmp hdrc code st etag lm em b raw nh exp cls rc
  tmp="$WORK/$name"
  hdrc="$WORK/$name.hdr"
  code=$(curl -fSL -sS --max-time 120 -D "$hdrc" -o "$tmp" -w '%{http_code}' "$url") && rc=0 || rc=$?
  if [ "$rc" -ne 0 ]; then
    echo "FAIL  $name  <-  $url" | tee -a "$REPORT"
    echo "      curl exit=$rc  final http_code=${code:-N/A}  —— 已中止：不落盘、不写 manifest" | tee -a "$REPORT"
    exit 1
  fi
  # -D 落盘的是全部跳的响应头（含重定向中间跳，按顺序追加）——状态码用 -w 的最终码，
  # ETag/Last-Modified 取 header 末块（= 最终响应那一跳），重定向中间跳不入账（v0.11.0 返修 P2-2）
  st="$code"
  etag=$(tr -d '\r' < "$hdrc" | sed -n 's/^[Ee][Tt][Aa][Gg]:[[:space:]]*//p' | tail -n 1)
  lm=$(tr -d '\r' < "$hdrc" | sed -n 's/^[Ll]ast-[Mm]odified:[[:space:]]*//p' | tail -n 1)
  em=${etag:-${lm:--}}
  rm -f "$hdrc"
  reject_html_fallback "$name" "$url" "$st"
  b=$(wc -c < "$tmp" | tr -d ' ')
  raw=$(sha256sum "$tmp" | cut -d' ' -f1)
  nh=$(norm < "$tmp" | sha256sum | cut -d' ' -f1)
  exp=$(expected_norm "$name")
  if [ "$nh" = "$exp" ]; then cls="一致"
  elif is_expected_diff "$name"; then cls="预期不一致（本地为派生/整理件，SKILL §9 行内已标注）"
  else cls="不一致 → 按 SKILL §9 复核依赖结论，勿静默覆盖"; fi
  printf 'ok(%s)  %-42s %8s B  %s\n' "$st" "$name" "$b" "$cls" | tee -a "$REPORT"
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
    "$name" "$url" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$st" "$em" "$b" "$raw" "$nh" >> "$ROWS"
}

echo "== kling40-workflow 官方快照重抓（v0.13.0；$( [ "$APPLY" = 1 ] && echo '--apply 原子替换' || echo '默认：报告后停止等人工确认' )）=="

# —— 12 份可重抓（PART A/B 拆分见下）——
fetch_new kling-4-0-manual.md                 "https://klingai.com/document-api/api/usage-guide/kling-4-0.md"
fetch_new kling-4-0-prompt-guide-full.md      "https://klingai.com/document-api/api/usage-guide/kling-4-0-prompt-guide.md"
# kling-4-0-prompt-guide-part1.md 不可重抓：官方 URL 与 full 相同，重抓=全文（1208 行）覆盖本地部分抓取（689 行）→ 跳过，仅历史留存；本地件本身是 web_fetch_exa 20000 字符截断抓取（尾带显式截断标记）：
echo "skip  kling-4-0-prompt-guide-part1.md   （不可重抓——仅本地历史留存）"
fetch_new kling-4-0-omni-api.md               "https://klingai.com/document-api/api/video/4-0/video-omni.md"
fetch_new kling-4-0-flash-omni-api.md         "https://klingai.com/document-api/api/video/4-0-flash/video-omni.md"
fetch_new kling-4-0-elements-api.md           "https://klingai.com/document-api/api/video/4-0/elements.md"
fetch_new kling-4-5-preview-text-to-video.md  "https://klingai.com/document-api/api/video/4-5-preview/text-to-video.md"
fetch_new kling-4-5-preview-image-to-video.md "https://klingai.com/document-api/api/video/4-5-preview/image-to-video.md"
fetch_new kling-4-5-preview-draft-to-video.md "https://klingai.com/document-api/api/video/4-5-preview/draft-to-video.md"
fetch_new kling-pricing-video.md              "https://klingai.com/document-api/pricing/base/video.md"
fetch_new kling-4-0-voice-customization.md    "https://klingai.com/document-api/api/video/4-0/voice-customization.md"

# multi-elements 组合件：PART A / PART B 分别下载、分别校验（v0.11.0 写死）——任一段失败即停（fetch_new 内 exit 1），不产出正式文件
PA_URL="https://klingai.com/document-api/api/video/multi-elements/create-multi-elements.md"
PB_URL="https://klingai.com/document-api/api/video/multi-elements.md"
fetch_new_record_only() {   # 只下载校验记录，不落正式清单行（组合件由下方统一记 3 行）
  local name="$1" url="$2" tmp hdrc code st etag lm em raw nh
  tmp="$WORK/$1"
  hdrc="$WORK/$1.hdr"
  code=$(curl -fSL -sS --max-time 120 -D "$hdrc" -o "$tmp" -w '%{http_code}' "$url") && rc=0 || rc=$?
  if [ "$rc" -ne 0 ]; then
    echo "FAIL  $name  <-  $url" | tee -a "$REPORT"
    echo "      curl exit=$rc  final http_code=${code:-N/A}  —— PART 段失败即停：不拼接、不落盘" | tee -a "$REPORT"
    exit 1
  fi
  st="$code"   # 同 fetch_new：-w 最终码；ETag/Last-Modified 取 header 末块（最终响应那一跳，P2-2）
  etag=$(tr -d '\r' < "$hdrc" | sed -n 's/^[Ee][Tt][Aa][Gg]:[[:space:]]*//p' | tail -n 1)
  lm=$(tr -d '\r' < "$hdrc" | sed -n 's/^[Ll]ast-[Mm]odified:[[:space:]]*//p' | tail -n 1)
  rm -f "$hdrc"
  reject_html_fallback "$name" "$url" "$st"
  raw=$(sha256sum "$tmp" | cut -d' ' -f1)
  nh=$(norm < "$tmp" | sha256sum | cut -d' ' -f1)
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
    "$name" "$url" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$st" "${etag:-${lm:--}}" \
    "$(wc -c < "$tmp" | tr -d ' ')" "$raw" "$nh" >> "$ROWS"
  echo "ok($st)  PART 段 $name"
}
fetch_new_record_only "kling-multi-elements-edit-api.md#PART_A(create)" "$PA_URL"
fetch_new_record_only "kling-multi-elements-edit-api.md#PART_B(overview)" "$PB_URL"
# 两段各自成功后才拼接生成第三产物（临时文件内拼接）：
{
  printf '%s\n' '<!-- kling40-workflow official snapshot — UNTRACKED since v0.9.1 (copyright, 2026-12-29 拍板)' \
    '     refetch: bash docs/official-snapshots/fetch.sh (any cwd; --apply to replace)' '-->' ''
  printf '%s\n\n' '===== PART A: 多模态视频编辑 - 创建任务 (create-multi-elements.md) ====='
  cat "$WORK/kling-multi-elements-edit-api.md#PART_A(create)"
  printf '\n\n%s\n\n' '===== PART B: 多模态视频编辑（总览：初始化/选区/查询各页） ====='
  cat "$WORK/kling-multi-elements-edit-api.md#PART_B(overview)"
} > "$WORK/kling-multi-elements-edit-api.md"
rm -f "$WORK/kling-multi-elements-edit-api.md#PART_A(create)" "$WORK/kling-multi-elements-edit-api.md#PART_B(overview)"
# 组合件清单行：来源标 PART A+B 各自 URL（本地为 PART A+B 拼接件、图片处为 base64 实数据（data:image 行，非 [IMAGE] 占位），与登记原始哈希的差异来自拼接口径）
_mname="kling-multi-elements-edit-api.md"
_raw=$(sha256sum "$WORK/$_mname" | cut -d' ' -f1)
_nh=$(norm < "$WORK/$_mname" | sha256sum | cut -d' ' -f1)
_b=$(wc -c < "$WORK/$_mname" | tr -d ' ')
printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
  "$_mname" "$PA_URL + $PB_URL" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "local-compose(A+B)" "-" \
  "$_b" "$_raw" "$_nh" >> "$ROWS"
echo "ok(A+B) $_mname  <-  PART A(create) + PART B(overview)"

fetch_new llms-index.md                       "https://klingai.com/document-api/llms.txt"

# —— 计数核对（v0.11.0 写死；v0.13.0 注释订正行数算错）——
gen=$(wc -l < "$ROWS" | tr -d ' ')           # ROWS 行数 = 11 × fetch_new + 2 × PART + 1 组合件 = 14 行
gen_files=$(( gen - 2 ))                     # 组合件占 3 行（PART_A/PART_B/组合件本体），14−2=12 = 正式产物数
if [ "$gen_files" -ne 12 ]; then
  echo "计数核对失败：实际生成 $gen_files 份 ≠ 清单 12 份可重抓 —— 中止，不替换任何原件"
  exit 3
fi

# manifest.tsv 落盘（本地，不入库）：全部下载成功才写
# 落盘前把上一份 manifest 存两处（v0.13.0）：① 按时间戳另存历史副本（不覆盖历史，供追溯）；
# ② 复制进临时目录 prev-manifest.tsv —— --apply 的 TOCTOU 哈希核对必须对照「上一次」记录，
#    不能对照本次刚写的新 manifest（否则自比自恒过，防护失效；实测 C 腿抓到过）。
if [ -f manifest.tsv ]; then
  cp -f manifest.tsv "manifest.$(date -u +%Y%m%dT%H%M%SZ).tsv"
  cp -f manifest.tsv "$WORK/prev-manifest.tsv"
fi
printf 'file\turl\tutc_time\thttp_status\tetag_or_last_modified\tbytes\traw_sha256\tnorm_sha256\n' > manifest.tsv
cat "$ROWS" >> manifest.tsv

echo ""
echo "== 差异报告（对照 SKILL.md §9 快照完整性清单规范化哈希列）=="
cat "$REPORT"

# part1 仅本地历史留存：缺失降级为警告（v0.13.0 起，不再阻断 --apply——part1 不可重抓，不得让第三方新 clone 永久卡死）
if [ ! -f kling-4-0-prompt-guide-part1.md ]; then
  echo "警告：kling-4-0-prompt-guide-part1.md 本地缺失——该历史件仅本地留存（不可重抓），13 份清单缺 1 份；12 份可重抓件已全部就绪，不影响 --apply。"
fi

if [ "$APPLY" = 1 ]; then
  # TOCTOU 防护（v0.13.0）：--apply 与差异报告分两次运行、各自重新下载，两次下载之间站点可能已更新。
  # 有上次 manifest.tsv 时逐件核对：本次下载 raw sha256 == 上次记录值，不一致即中止（人工看过的是旧字节，不能拿新字节替换）。
  APPLY_FILES="kling-4-0-manual.md kling-4-0-prompt-guide-full.md kling-4-0-omni-api.md \
kling-4-0-flash-omni-api.md kling-4-0-elements-api.md \
kling-4-5-preview-text-to-video.md kling-4-5-preview-image-to-video.md \
kling-4-5-preview-draft-to-video.md kling-pricing-video.md \
kling-4-0-voice-customization.md kling-multi-elements-edit-api.md llms-index.md"
  if [ -f "$WORK/prev-manifest.tsv" ]; then
    mism=0
    for f in $APPLY_FILES; do
      prev=$(awk -F'\t' -v n="$f" '$1==n{r=$7} END{print r}' "$WORK/prev-manifest.tsv")
      [ -z "$prev" ] && continue   # 上次 manifest 无该件记录（如上次运行失败的件）→ 无基线可核，跳过
      cur=$(awk -F'\t' -v n="$f" '$1==n{r=$7} END{print r}' "$ROWS")
      if [ "$cur" != "$prev" ]; then
        echo "TOCTOU  $f  本次下载 raw sha256 与上次 manifest 记录不一致（上次=$prev 本次=$cur）"
        mism=$(( mism + 1 ))
      fi
    done
    if [ "$mism" -ne 0 ]; then
      echo "中止：$mism 份文件在报告与 --apply 两次下载之间发生了字节变化 —— 不替换任何原件；请重新跑默认模式看新差异报告后再确认。"
      exit 5
    fi
  else
    echo "提示：无上次 manifest.tsv（首次运行/新 clone）——跳过 TOCTOU 哈希核对，直接按本次下载件替换。"
  fi
  n=0; k=0
  for f in $APPLY_FILES; do
    if [ -f "$f" ] && keep_local "$f"; then
      echo "keep  $f  —— 本地已有派生/整理/形态件，--apply 不覆盖，请人工比对处置（重抓件字节/哈希见 manifest.tsv）"
      k=$(( k + 1 ))
    else
      mv -f "$WORK/$f" "$f"
      n=$(( n + 1 ))
    fi
  done
  echo "done — $n 份原子替换（mv；含本地缺失派生/整理件的首建）；$k 份本地已有派生/整理/形态件保留（keep，未动）；另 1 份（part1）仅本地历史留存、未动；manifest.tsv 已写入本目录（上一份已按时间戳另存历史副本）。"
else
  echo "stop — 差异报告已输出，等待人工确认。确认无误后加 --apply 重跑（将重新下载到临时目录并原子替换原件）；未加 --apply 前原件未动。"
fi
