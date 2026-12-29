# ============================================================================
# Vendored into kling40-workflow from kling45-workflow @ 25e3086 (v1.2.1), 2026-12-29.
# 适配说明（kling40）：按本仓 §4 Step 12 现行口径改写（改写而非照抄）：CLI omni_ref_video 无首/尾帧槽位、尾帧接力仅 API 路径适用、CLI 分段边界=硬切——docstring 与确认清单重写为 kling40 纪律（身份参考不自动携带/每段重绑 image_1..N）；尾帧抽取+状态登记函数体保持上游实现（该机制对 API 路径仍成立）。kling45 的「Stage 12」编号在本仓对应 §4 Step 12。
# 除上述适配点外与上游逐字节一致；上游本体更新时按本 provenance 头重新 diff。
# ============================================================================
#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""segment_chain.py — API 路径分段接力（kling40 §4 Step 12）工具化：干净版尾帧 → 下段首帧锚 + 续接状态。

适用范围（kling40 §4 Step 12 现行口径——与 kling45 原版假设不同，改写而非照抄）：
  - **仅 API 路径适用**：尾帧抽帧接力只在 API 侧可行（下段 first_frame = 上一段末帧）；
  - **CLI 路径不适用本工具**：CLI omni_ref_video 无首/尾帧槽位（无可抽的尾帧、无可钉的接力首帧），
    CLI 分段边界 = 硬切——段间连续性靠分镜设计（Step 4 已把切点定在分段边界）+ 每段重新绑定
    image_1..N，不靠抽帧接力；本工具产出的锚图对 CLI 路径没有可用槽位，勿硬塞；
  - 身份参考图**永不跨段自动携带**（identity references never carry over by themselves）——
    每段生成必须重新附上全部参考图。

把 Step 12 的纯文字规程做成一条命令：
  python tools/segment_chain.py seg01-clean.mp4
  → 截取第 N 段干净版成片（无字幕/无叠字）末尾最后一帧，存为第 N+1 段首帧锚图
    （默认命名 seg{N+1:02d}-first-frame.jpg，与续接状态文件同目录）；
  → 更新跨段持久状态文件（默认 chain-state.json）：段号、成片路径、尾帧时间码、锚图路径；
  → 打印下一段开工前需要人工确认的项（接力/硬切纪律清单）。

用法:
  # 正式：截尾帧 + 更新状态 + 打印确认清单
  python tools/segment_chain.py seg01-clean.mp4

  # 指定段号与状态文件（默认段号取状态文件里的 next_segment，首段为 1）
  python tools/segment_chain.py seg02-clean.mp4 --segment 2 --state film/chain-state.json

  # 预演：只探测尾帧时间码并打印计划与确认清单，不写锚图、不改状态文件
  python tools/segment_chain.py seg01-clean.mp4 --dry-run

可选参数:
  --state PATH     跨段持久状态 JSON（默认 chain-state.json，工作目录）
  --segment N      本段段号（缺省 = 状态文件 next_segment，无状态文件时为 1）
  --out PATH       锚图输出路径（缺省 <状态文件目录>/seg{N+1:02d}-first-frame.jpg）
  --window S       尾帧搜索窗口秒（默认 1.0：取末尾 1s 内的最后一帧）
  --force          同段号已登记时允许覆盖重登记（默认拒绝，防误覆盖）

规则（kling40 SKILL.md §4 Step 12）:
  - 输入必须是干净版成片（无字幕/无叠字）——字幕与终检在全片拼接后统一做；
  - 状态跨段持久：物理后果（被咬/湿身/变身等状态变体）永不重置，工具只负责
    把「上一段终态」登记下来并提醒人核对，内容延续靠人在下段 prompt 里逐字写入；
  - 纯 Python 标准库 + ffmpeg，零第三方依赖；--dry-run 零写入。
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile
from datetime import datetime

STATE_FILENAME = "chain-state.json"
ANCHOR_TEMPLATE = "seg{:02d}-first-frame.jpg"


class ProbeError(RuntimeError):
    """v1.1.7：探测类失败的统一出口——此前 ffprobe_json/probe_info 失败返回 int 2，调用方
    probe_info/image_dims 立即 d.get() 抛 AttributeError（裸 traceback）。现在一律抛 ProbeError，
    由 main() 收敛为 stderr 消息 + 退出码 2。"""


def ffprobe_json(path):
    r = subprocess.run(["ffprobe", "-v", "quiet", "-show_entries",
                        "format=duration:stream=width,height,codec_type",
                        "-print_format", "json", path], capture_output=True, text=True)
    if r.returncode != 0:
        raise ProbeError("ffprobe 失败: %s\n%s" % (path, r.stderr[-400:]))
    try:
        return json.loads(r.stdout)
    except ValueError as e:
        raise ProbeError("ffprobe 输出非 JSON: %s (%s)" % (path, e))


def probe_info(video):
    d = ffprobe_json(video)
    vids = [s for s in d.get("streams", []) if s.get("codec_type") == "video"]
    if not vids:
        raise ProbeError("无视频流: %s" % video)
    fmt_dur = d.get("format", {}).get("duration")
    if fmt_dur is None:   # v1.1.8：无 duration 的媒体（PNG 等图片文件）走 ProbeError 统一出口，不再裸 KeyError + traceback
        raise ProbeError("ffprobe 无 duration（非时间型媒体？）: %s" % video)
    try:
        dur = float(fmt_dur)
    except (TypeError, ValueError) as e:
        raise ProbeError("ffprobe duration 不可解析（%r）: %s (%s)" % (fmt_dur, video, e))
    return {"duration": dur,
            "width": vids[0].get("width"), "height": vids[0].get("height")}


def last_frame_time(video, window):
    """末尾 window 秒内最后一帧的时间码（秒）。

    ffmpeg -sseof 从文件尾往前 window 秒开始解码到 EOF，showinfo 逐帧打印 pts_time，
    取最大值即最后一帧（读操作，--dry-run 也只做这一步探测）。
    """
    r = subprocess.run(["ffmpeg", "-v", "info", "-sseof", "-%s" % window, "-i", video,
                        "-copyts", "-vf", "showinfo", "-f", "null", "-"],
                       capture_output=True, text=True)
    pts = []
    for seg in r.stderr.split("pts_time:")[1:]:
        tok = seg.split()[0].strip()
        try:
            pts.append(float(tok))
        except ValueError:
            continue
    if not pts:
        sys.stderr.write("末尾 %ss 内未解码到任何帧（视频损坏或窗口过小）\n" % window)
        return None
    return max(pts)


def extract_frame(video, t, out):
    """精确到帧截取：-ss 输入侧定位（解码到指定 pts），取恰好 1 帧存 JPEG。"""
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", repr(t), "-i", video,
                        "-frames:v", "1", "-q:v", "2", out], capture_output=True, text=True)
    if r.returncode != 0 or not os.path.isfile(out):
        sys.stderr.write("截帧失败 t=%s: %s\n" % (t, r.stderr[-400:]))
        return 2
    return 0


def image_dims(path):
    d = ffprobe_json(path)
    v = [s for s in d.get("streams", []) if s.get("codec_type") == "video"]
    if not v:   # v1.1.7：原返回 (None, None) 会被主流程读成「尺寸不一致」的怪消息，改为统一出口
        raise ProbeError("锚图尺寸不可读（无视频流）: %s" % path)
    return (v[0].get("width"), v[0].get("height"))


def load_state(path):
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return {"segments": [], "next_segment": 1}


def save_state(path, state):
    """原子写：临时文件 + os.replace，防半写状态文件。"""
    fd, tmp = tempfile.mkstemp(prefix="chain-state-", dir=os.path.dirname(os.path.abspath(path)) or ".")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=1)
    os.replace(tmp, path)


def checklist(state, seg_no):
    """下一段开工前需人工确认的项（kling40 §4 Step 12 口径：API 接力 + CLI 硬切边界纪律）。"""
    prev = None
    for s in state["segments"]:
        if s["segment"] == seg_no:
            prev = s
    L = [
        "下一段（seg%02d）开工前人工确认清单：" % (seg_no + 1),
        "  1. 路径自检：本工具仅服务 API 路径接力——CLI 路径（omni_ref_video 无首/尾帧槽位）分段边界=硬切，不使用锚图接力；",
        "  2. 身份参考不自动携带：下段生成必须重新附上全部 image_1..N（参考图永不跨段自动延续）；",
        "  3. 状态变体延续：上一段终态的物理后果（被咬/湿身/变身/破损等）必须逐字写进下段每个 prompt——永不重置；",
        "  4. 道具时间线跨段：已出场道具不得消失或凭空重置；未出场的道具不得提前出现；",
        "  5. 正典措辞逐字复制（禁同义词）：世界观常量块、服装/伤害状态与上一段终态一致；",
        "  6. 生成参数：按交付规格显式传画幅/分辨率/时长；分段边界已在分镜阶段定为硬切（Step 4）。",
    ]
    if prev:
        L.insert(1, "  上一段登记：seg%02d=%s，尾帧 t=%.3fs → %s" %
                 (prev["segment"], prev.get("video"), prev.get("tail_time", -1), prev.get("anchor")))
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description="API 路径分段接力：干净版尾帧 → 下段首帧锚 + 续接状态（§4 Step 12 工具化；CLI 路径=硬切，不适用）")
    ap.add_argument("video", help="第 N 段的干净版成片（无字幕/无叠字）")
    ap.add_argument("--state", default=STATE_FILENAME, help="跨段持久状态 JSON（默认 %s）" % STATE_FILENAME)
    ap.add_argument("--segment", type=int, default=None,
                    help="本段段号（缺省 = 状态文件 next_segment，无状态文件时为 1）")
    ap.add_argument("--out", default=None,
                    help="锚图输出路径（缺省 <状态文件目录>/seg{N+1:02d}-first-frame.jpg）")
    ap.add_argument("--window", type=float, default=1.0, help="尾帧搜索窗口秒（默认 1.0）")
    ap.add_argument("--force", action="store_true", help="同段号已登记时允许覆盖重登记")
    ap.add_argument("--dry-run", action="store_true", help="只探测并打印计划，不写锚图、不改状态文件")
    args = ap.parse_args()

    if not os.path.isfile(args.video):
        sys.stderr.write("成片不存在: %s\n" % args.video)
        return 2
    state = load_state(args.state)
    seg_no = args.segment if args.segment is not None else int(state.get("next_segment", 1))
    dup = [s for s in state["segments"] if s["segment"] == seg_no]
    if dup and not args.force:
        sys.stderr.write("段号 %d 已登记（%s）；确认覆盖请加 --force\n" % (seg_no, dup[0].get("video")))
        return 2
    if args.window <= 0:
        sys.stderr.write("--window 必须为正数\n")
        return 2

    try:
        info = probe_info(args.video)
    except ProbeError as e:   # v1.1.7：统一失败出口（友好消息 + 退出码 2，无裸 traceback）
        sys.stderr.write("%s\n" % e)
        return 2
    tail_t = last_frame_time(args.video, args.window)
    if tail_t is None:
        return 2
    tail_t = min(tail_t, info["duration"])  # 防浮点越界

    if args.out:
        anchor = args.out
    else:
        state_dir = os.path.dirname(os.path.abspath(args.state))
        anchor = os.path.join(state_dir, ANCHOR_TEMPLATE.format(seg_no + 1))

    print("video: %s | %.3fs | %dx%d" % (args.video, info["duration"], info["width"], info["height"]))
    print("segment %d 尾帧: t=%.3fs（窗口末尾 %.1fs 内最后一帧）" % (seg_no, tail_t, args.window))
    print("下段锚图: %s" % anchor)
    print(checklist(state, seg_no))

    if args.dry_run:
        print("DRY-RUN: 未写锚图、未更新 %s" % args.state)
        return 0

    rc = extract_frame(args.video, tail_t, anchor)
    if rc:
        return rc
    try:
        w, h = image_dims(anchor)
    except ProbeError as e:
        sys.stderr.write("%s\n" % e)
        return 2
    if (w, h) != (info["width"], info["height"]):
        sys.stderr.write("锚图尺寸 %sx%s 与成片 %dx%d 不一致，拒绝登记\n" % (w, h, info["width"], info["height"]))
        return 2

    rec = {"segment": seg_no, "video": os.path.abspath(args.video), "duration": round(info["duration"], 3),
           "tail_time": round(tail_t, 3), "window": args.window,
           "anchor": os.path.abspath(anchor), "anchor_size": [w, h],
           "extracted_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
    state["segments"] = [s for s in state["segments"] if s["segment"] != seg_no] + [rec]
    state["segments"].sort(key=lambda s: s["segment"])
    state["next_segment"] = max(s["segment"] for s in state["segments"]) + 1
    save_state(args.state, state)
    print("state updated: %s（next_segment=%d）" % (os.path.abspath(args.state), state["next_segment"]))
    print("ANCHOR OK: %s" % anchor)
    return 0


if __name__ == "__main__":
    sys.exit(main())
