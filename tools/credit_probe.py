#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""credit_probe.py — kling40 价格探针包装（SKILL §1 iron rule 的工具化）：探针前算预算、探针后对账。

SKILL §1 iron rule — price probe before every campaign：每次开工先在**确切的**
model/resolution/参考图张数上跑最短任务（3s），读 `creditsConsumed`，再算整片预算。
本工具把这条铁律拆成两半：

  parse — 对账：从 kling CLI 任务 JSON / 提交日志解析 creditsConsumed，反推灵感值/秒，
          与 SKILL §1 已测锚点（4.0 720p = 10 灵感值/s [MEAS]；4.5 480p = 4 灵感值/s [MEAS]）
          对账并输出偏差；3s 探针（≈30）与 30s×imageCount 2 双条（≈600）两个预算折算锚点
          顺带折算。
  run   — 构造：按 model/resolution/参考图张数拼出 3s 探针的完整 omni_ref_video argv
          （模板 A，SKILL §4 Canonical）+ 预算估算。**默认 dry-run 只打印，显式 --execute
          才真调 kling CLI**（防误触真跑、真扣灵感值）。

用法:
  # 对账：探针跑完后把任务 JSON / 日志喂进来
  python tools/credit_probe.py parse task.json
  python tools/credit_probe.py parse submit.log --model kling-video-v4_0 --resolution 720p --duration 3

  # 构造探针命令（dry-run，零消耗）
  python tools/credit_probe.py run --model kling-video-v4_0 --resolution 720p \\
      --image charA.png --image charB.png

  # 真跑（扣灵感值！必须显式 --execute）
  python tools/credit_probe.py run --model kling-video-v4_0 --resolution 720p \\
      --image charA.png --image charB.png --execute

口径（全部来自 SKILL.md，不在本文件另立数字）：
  - 已测单价 [MEAS 2026-12-28]：4.0 720p = 10 灵感值/s；4.5 480p = 4 灵感值/s。
    其余 model/resolution（4.0 1080p/4K、Flash 全档）CLI 灵感值单价**未实测** [UNVERIFIED]——
    run 侧不给估算数字（只提示先探），parse 侧只报实测灵感值/秒、不做锚点对账。
  - 计费口径假设：输出条数线性计费（输出秒 = duration × imageCount）——imageCount=2 恰扣 60 的
    结论属 imageCount>1 计费线性的**待确认项**（SKILL §4 Open probes），parse 输出按此口径反推并显式标注。
  - 参考图张数不计费 [DOC 推断 + SKILL §4 Open probes 待确认]——parse 只按输出秒反推，不按参考图数放大。
  - 测试只喂 fixture（零网络零积分）；任何测试路径禁止真调 kling CLI。
"""
import argparse
import json
import re
import shlex
import subprocess
import sys

# SKILL §1 [MEAS 2026-12-28] 已测锚点：(model, resolution) -> 灵感值/秒。只有实测过的才进表。
ANCHOR_RATES = {
    ("kling-video-v4_0", "720p"): 10.0,
    ("kling-video-v4_5_preview", "480p"): 4.0,
}
PROBE_DURATION = 3          # iron rule：最短任务 = 3s
DRIFT_PCT_LIMIT = 5.0       # 偏差超过 5% 判 MISMATCH（单价漂移/计费口径变化的信号，报批不自行加注）


def _walk_credits(obj):
    """递归收集 JSON 里的 creditsConsumed 与任务参数（键名按 kling 任务详情/CLI 日志常见形态）。"""
    found = {}
    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                kl = str(k).lower()
                if kl == "creditsconsumed" and isinstance(v, (int, float)):
                    found["credits"] = float(v)
                elif kl in ("model_name", "model") and isinstance(v, str) and "model" not in found:
                    found["model"] = v
                elif kl == "resolution" and isinstance(v, str) and "resolution" not in found:
                    found["resolution"] = v
                elif kl == "duration":
                    try:
                        found.setdefault("duration", float(str(v).strip()))
                    except ValueError:
                        pass
                elif kl in ("imagecount", "image_count") and isinstance(v, (int, float)):
                    found["image_count"] = int(v)
                elif kl in ("refer_image", "refer_images", "image_list") and isinstance(v, list):
                    found["ref_images"] = len(v)
                walk(v)
        elif isinstance(o, list):
            for x in o:
                walk(x)
    walk(obj)
    return found


def _parse_text(text):
    """从 CLI 提交日志 / 非 JSON 文本提取同款字段（ tolerant：字段缺失就让调用方补 CLI 参数）。"""
    found = {}
    m = re.search(r'creditsConsumed\W{0,3}(\d+(?:\.\d+)?)', text)
    if m:
        found["credits"] = float(m.group(1))
    for pat, key, cast in (
            (r'--model\s+(\S+)', "model", str),
            (r'--resolution\s+(\S+)', "resolution", str),
            (r'--duration\s+("?)(\d+(?:\.\d+)?)\1', "duration", float),
            (r'--imageCount\s+(\d+)', "image_count", int)):
        m = re.search(pat, text)
        if m:
            found[key] = cast(m.group(m.lastindex))
    found["ref_images"] = len(re.findall(r'--image(?:=|\s+)\S+', text)) or None
    return found


def extract_usage(path):
    """读任务 JSON / 日志文件，返回字段字典（credits / model / resolution / duration / image_count / ref_images）。"""
    raw = open(path, encoding="utf-8", errors="replace").read()
    found = {}
    try:
        found = _walk_credits(json.loads(raw))
    except (json.JSONDecodeError, ValueError):
        pass
    if not found or "credits" not in found:
        for k, v in _parse_text(raw).items():
            found.setdefault(k, v)
    return found


def parse_cmd(args):
    try:
        found = extract_usage(args.file)
    except OSError as e:
        raise SystemExit("读不到输入文件：%s（%s）" % (args.file, e))
    if "credits" not in found:
        raise SystemExit("输入里没找到 creditsConsumed（JSON 或日志形态都试过）：%s" % args.file)

    # CLI 参数兜底：日志里没写的字段允许命令行补（补的值标 [from CLI]）
    model = found.get("model") or args.model
    resolution = found.get("resolution") or args.resolution
    duration = found.get("duration") or args.duration
    image_count = found.get("image_count") or args.image_count or 1
    ref_images = found.get("ref_images") or args.ref_images

    credits = found["credits"]
    # v0.17.0 返修 P3：负/零 duration（同族负/零 imageCount）会反推出「实测单价 −10.00 灵感值/s」
    # 「预算折算 −600」类无意义数字且不报错——显式拒绝，让坏输入在入口就停。
    if duration is not None and duration <= 0:
        raise SystemExit("duration 必须 > 0，got: %g（负/零时长反推出的单价与预算无意义，检查输入来源或 --duration 补值）"
                         % duration)
    if image_count <= 0:
        raise SystemExit("imageCount 必须 > 0，got: %d（负/零条数反推出的单价与预算无意义，检查输入来源）" % image_count)
    out_seconds = float(duration) * image_count if duration else None
    rate = credits / out_seconds if out_seconds else None

    print("== credit_probe parse ==")
    print("file          :", args.file)
    print("creditsConsumed:", "%g" % credits)
    print("model         :", model or "（未知，--model 补）")
    print("resolution    :", resolution or "（未知，--resolution 补）")
    print("duration      :", duration if duration else "（未知，--duration 补）", "s/条")
    print("imageCount    :", image_count, "条")
    print("参考图张数     :", ref_images if ref_images else "未识别（参考图不计费，仅记录）")
    if out_seconds is None:
        print("单价          : 无法反推（缺 duration——用 --duration 补）")
        return 0
    print("输出秒        : %g s × %d 条 = %g s（线性计费口径，imageCount 线性结论待实扣确认——SKILL §4 Open probes）"
          % (duration, image_count, out_seconds))
    print("实测单价       : %.2f 灵感值/s" % rate)

    anchor = ANCHOR_RATES.get((model, resolution))
    if anchor is None:
        print("锚点对账       : [UNVERIFIED] 该 model/resolution 无已测单价锚点——只报实测值，不对账。")
    else:
        expected = out_seconds * anchor
        dev = credits - expected
        dev_pct = dev / expected * 100.0
        verdict = "一致" if abs(dev_pct) <= DRIFT_PCT_LIMIT else "MISMATCH（超 ±%g%%——单价漂移或计费口径变化，停下报批，不自行加注）" % DRIFT_PCT_LIMIT
        print("锚点对账       : %s %g 灵感值/s → 预期 %g 灵感值，实测 %g，偏差 %+.2f（%+.2f%%）→ %s"
              % (model, anchor, expected, credits, dev, dev_pct, verdict))
        if duration == PROBE_DURATION:
            probe_expected = anchor * PROBE_DURATION
            print("3s 探针锚点     : SKILL §1「3s 探针 ≈ %g 灵感值」→ 本次实测 %g，偏差 %+.2f"
                  % (probe_expected, credits, credits - probe_expected))
        if image_count >= 2:
            print("双条计费核     : imageCount=%d → 输出秒 %g × %g = 预期 %g（30s×%d 条 ≈ 600 锚点同口径）"
                  % (image_count, out_seconds, anchor, out_seconds * anchor, image_count))
    print("预算折算       : 按本次实测单价，30s × imageCount 2 ≈ %g 灵感值%s"
          % (rate * 30 * 2 if rate else 0,
             "" if rate else "（单价未取得，无法折算）"))
    return 0


def build_argv(args):
    """按模板 A（SKILL §4 Canonical，仅参考图）拼 3s 探针 argv。"""
    argv = ["kling", "omni_ref_video",
            "--model", args.model,
            "--prompt", args.prompt,
            "--duration", str(args.duration),
            "--resolution", args.resolution,
            "--aspect_ratio", args.aspect_ratio,
            "--hdr", "none",
            "--imageCount", str(args.image_count),
            "--prefer_multi_shots", "true",
            "--enable_audio", "true",
            "--keepOriginalSound", "false"]
    for p in args.image:
        argv += ["--image", p]
    return argv


def run_cmd(args):
    argv = build_argv(args)
    n_refs = len(args.image)
    print("== credit_probe run（%s）==" % ("EXECUTE——真调 kling CLI，将扣灵感值" if args.execute else "DRY-RUN——只打印，不执行（显式 --execute 才真跑）"))
    print("argv          :")
    print("  " + shlex.join(argv))
    print("model/resolution/参考图: %s / %s / %d 张" % (args.model, args.resolution, n_refs))
    print("duration/imageCount   : %d s / %d 条（探针 = 最短任务，输出秒 %d）"
          % (args.duration, args.image_count, args.duration * args.image_count))

    anchor = ANCHOR_RATES.get((args.model, args.resolution))
    out_seconds = args.duration * args.image_count
    if anchor is None:
        print("预算估算       : [UNVERIFIED] %s @ %s 无已测灵感值单价——本工具拒绝给估算数字。" % (args.model, args.resolution))
        print("              先在此档位跑一次 3s 探针（--execute），再 parse 对账取得实测单价。")
    else:
        est = out_seconds * anchor
        print("预算估算       : %d s × %d 条 × %g 灵感值/s = %g 灵感值（锚点 [MEAS]；实际以 creditsConsumed 为准）"
              % (args.duration, args.image_count, anchor, est))
        if args.duration == PROBE_DURATION and args.image_count == 1:
            print("锚点交叉核     : 3s 探针 ≈ %g 灵感值；30s × imageCount 2 ≈ %g 灵感值（SKILL §1 已测锚点折算，非验收门）"
                  % (anchor * 3, anchor * 60))
    print("Rule 0 提醒    : 参考图只能走 --image（image_1..image_10）；严禁 first_image / keyframe_*（image_to_video）——")
    print("              提交后核对日志「提交 inputs」行，多角色定妆照必须全部列在 image_N 下。")
    if not args.execute:
        print("未执行。确认预算后加 --execute 真跑；跑完用 parse 子命令对账 creditsConsumed。")
        return 0
    print("EXECUTE：提交中……（实际扣费以任务详情 creditsConsumed 为准）")
    r = subprocess.run(argv)
    if r.returncode != 0:
        print("kling CLI 退出码 %d——探针失败即停（探针不设重跑），先 kling feedback 再报批。" % r.returncode, file=sys.stderr)
        return r.returncode
    print("探针已提交。用 `python tools/credit_probe.py parse <任务JSON/日志>` 对账 creditsConsumed。")
    return 0


def main():
    ap = argparse.ArgumentParser(description="kling40 价格探针包装（parse 对账 / run 构造 3s 探针；默认 dry-run）")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("parse", help="解析任务 JSON/日志的 creditsConsumed，反推单价并与 §1 锚点对账")
    p.add_argument("file", help="kling 任务 JSON 或提交日志文件")
    p.add_argument("--model", default=None, help="日志缺 model 时补（如 kling-video-v4_0）")
    p.add_argument("--resolution", default=None, help="日志缺 resolution 时补（如 720p）")
    p.add_argument("--duration", type=float, default=None, help="日志缺 duration 时补（秒/条）")
    p.add_argument("--image-count", type=int, default=None, help="日志缺 imageCount 时补（输出条数）")
    p.add_argument("--ref-images", type=int, default=None, help="日志缺参考图张数时补（仅记录，不计费）")
    p.set_defaults(fn=parse_cmd)

    p = sub.add_parser("run", help="构造 3s 探针命令（默认 dry-run 打印 argv + 预算估算；--execute 才真调 CLI）")
    p.add_argument("--model", required=True, help="如 kling-video-v4_0")
    p.add_argument("--resolution", required=True, help="如 720p")
    p.add_argument("--duration", type=int, default=PROBE_DURATION, help="探针时长，默认 3s（iron rule：最短任务）")
    p.add_argument("--image-count", type=int, default=1, help="imageCount（输出条数），默认 1")
    p.add_argument("--aspect-ratio", default="<按交付规格>", help="按交付规格显式传画幅（默认占位，提交前必须替换）")
    p.add_argument("--prompt", default="3s 价格探针：单一静态主体居中不动，中性布光，无对话，无文字。",
                   help="探针提示词（默认中性原创内容，零 IP 元素）")
    p.add_argument("--image", action="append", default=[], help="参考图路径（可重复；按序 = image_1..N）")
    p.add_argument("--execute", action="store_true", help="真调 kling CLI（默认 dry-run；会扣灵感值）")
    p.set_defaults(fn=run_cmd)

    args = ap.parse_args()
    sys.exit(args.fn(args))


if __name__ == "__main__":
    main()
