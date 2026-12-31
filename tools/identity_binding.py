#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""identity_binding.py — 角色清单 → 身份锁块（kling40 原生工具，v0.17.0；SKILL §2 层1 / §5 逐拍锚定句四分型的工具化）。

把「每角色绑定句 + 每拍 IDENTITY RE-ANCHORS + 槽位预算核算」从手工拼写变成一条命令：
输入一份 JSON/YAML 角色清单，输出可直接粘进 prompt 的身份锁块（EN + zh 双语），共五段：
  ① ACTIVE REFERENCES 声明段（§5 第 2 段：one per subject/asset，每条以 100% 一致保留句收尾）；
  ② 每角色绑定句（§2 层1 口径：**外貌项未给就不写外貌；给了必须逐项一致** [FIELD 12-30]）；
  ③ 每拍 IDENTITY RE-ANCHORS 锚定句（§5 四分型模板：人脸型/产品型/场景型/非人主体型）；
  ④ 槽位预算核算（N 定妆+场景+尾帧 ≤10，image_1..image_10 [MEAS]；超限按 v0.16.0 C6 取舍顺序
     警告：先撤侧面图、正面定妆永不撤 [UNVERIFIED—待探针验证]，并提醒撤后图片N 全体重新编号）；
  ⑤ Rule 0 合规声明行（仅供 omni_ref_video 参考图槽接线，禁 first_image / keyframe_*）。

用法:
  python tools/identity_binding.py cast.json                       # 双语输出到 stdout
  python tools/identity_binding.py cast.json --lang zh --out lock.md
  python tools/identity_binding.py cast.yaml                       # YAML 需已安装 PyYAML

清单字段（JSON 形态；YAML 同构）:
{
  "project": "（可选）项目标签",
  "characters": [
    {"name": "角色A",                # 唯一必需字段
     "type": "face",                 # face|product|scene|nonhuman（人脸|产品|场景|非人主体），默认 face
     "slot": 1,                      # 参考图槽位号 image_N（1..10），默认按出现顺序编号
     "portrait": "frontal",          # frontal|side（正面定妆/侧面升级——C6 撤图顺序用它；默认 frontal）
     "appearance": ["深蓝工装", "红色安全帽"]}   # 可选：颜色/服饰逐项正典文案——给了就必须与定妆照逐项一致
  ],
  "tail_frame": {"slot": 10},        # 可选：CLI 尾帧参考图锚（v0.15.0，占最后一枚 --image）
  "beats": [                         # 可选：台词节拍表——逐拍锚定句的来源
    {"time": "0–8秒", "action": "角色A 起立汇报", "active": ["角色A", "角色B"]}
  ]
}

四分型模板（逐字对齐 SKILL §5，勿在本文件改写口径）：
  人脸型   `<时间>：<图片N>（<角色名>，保持相同面容、发型与服装）<动作/台词>`
  产品型   `<时间>：<图片N>（<产品名>，保持相同 logo、包装与形态）<动作>`
  场景型   `<时间>：<图片N>（<场景名>，保持相同布局、材质与光线）<事件>`
  非人主体 `<时间>：<图片N>（<主体名>，保持相同外形特征与配饰）<动作>`

示例全部去项目化（角色A/角色B）。纯 Python 标准库；YAML 走可选 PyYAML。
测试只跑本地夹具，零网络零积分。
"""
import argparse
import json
import os
import sys

MAX_SLOTS = 10   # image_1..image_10 [MEAS 2026-12-29]

# 四分型：type -> (中文名, 保留对象（绑定句）, 锚定句括注（逐拍）)
TYPE_TABLE = {
    "face":     ("人脸", "面容、发型与服装", "保持相同面容、发型与服装"),
    "product":  ("产品", "logo、包装与形态", "保持相同 logo、包装与形态"),
    "scene":    ("场景", "布局、材质与光线", "保持相同布局、材质与光线"),
    "nonhuman": ("非人主体", "外形特征与配饰", "保持相同外形特征与配饰"),
}
TYPE_TABLE_EN = {
    "face":     ("face", "face, hairstyle and outfit"),
    "product":  ("product", "logo, packaging and form"),
    "scene":    ("scene", "layout, materials and lighting"),
    "nonhuman": ("non-human subject", "shape features and accessories"),
}
# C6 取舍顺序（v0.16.0）：先撤侧面图，正面定妆永不撤 [UNVERIFIED—待探针验证]
DROP_ORDER_NOTE_ZH = "槽位超限 → 先撤侧面图（portrait=side；侧面为可选升级），正面定妆照永不撤 [UNVERIFIED—待探针验证]"
DROP_ORDER_NOTE_EN = ("over budget -> drop side-view portraits first (portrait=side; side views are the "
                      "optional upgrade), frontal portraits are never dropped [UNVERIFIED — pending 3s probe]")


def load_manifest(path):
    ext = os.path.splitext(path)[1].lower()
    raw = open(path, encoding="utf-8").read()
    if ext in (".yaml", ".yml"):
        try:
            import yaml  # 可选依赖：装了 PyYAML 才吃 YAML
        except ImportError:
            raise SystemExit("YAML 输入需要 PyYAML（pip install pyyaml），或改用 JSON 清单。")
        data = yaml.safe_load(raw)
    else:
        data = json.loads(raw)
    if not isinstance(data, dict) or not data.get("characters"):
        raise SystemExit("清单格式不对：需要含 characters 列表（每项至少 name）：%s" % path)
    return data


def _slot_value(raw, auto, label):
    """槽位号只收整数（v0.17.0 返修 P2-2）：浮点/非数字一律显式报错——int(1.5)==1 的静默截断会把
    声明的「图片1.5」悄悄当成「图片1」写满五段；falsy（缺省/空串/0）回落 auto 编号，与旧 or 语义一致。"""
    if raw is None or raw == "" or raw == 0:
        return auto
    if isinstance(raw, bool) or isinstance(raw, float):
        raise SystemExit("%s 必须是整数，got: %r（浮点一律不收，防 int() 静默截断）" % (label, raw))
    if isinstance(raw, int):
        return raw
    try:
        return int(str(raw).strip())
    except ValueError:
        raise SystemExit("%s 必须是整数，got: %r" % (label, raw))


def normalize(data):
    """补默认值：type/slot/portrait 归一，校验槽位与名字唯一性；返回 (characters, tail_frame, beats)。"""
    chars = []
    auto_slot = 0
    names = set()
    for c in data["characters"]:
        name = str(c.get("name") or "").strip()
        if not name:
            raise SystemExit("characters 里有缺 name 的条目")
        if name in names:
            raise SystemExit("角色名重复：%s（绑定句按名字索引，必须唯一）" % name)
        names.add(name)
        ctype = str(c.get("type") or "face").strip().lower()
        if ctype not in TYPE_TABLE:
            raise SystemExit("type 必须是 face|product|scene|nonhuman 之一，got: %s" % ctype)
        auto_slot += 1
        slot = _slot_value(c.get("slot"), auto_slot, "角色 %s 的 slot" % name)
        if slot < 1:
            raise SystemExit("slot 必须从 1 起：%s -> %d" % (name, slot))
        # 号码上界与计数超限都不在这里硬报错：都是合法输入，由 §④ 槽位预算核算执行——
        # 计数超限出 C6 取舍警告（先撤侧面图）；槽位号 >10 出「C6 越界警告」（重新编号）。（v0.17.0 返修 P2-1）
        portrait = str(c.get("portrait") or "frontal").strip().lower()
        if portrait not in ("frontal", "side"):
            raise SystemExit("portrait 必须是 frontal|side，got: %s" % portrait)
        appearance = [str(x).strip() for x in (c.get("appearance") or []) if str(x).strip()]
        chars.append({"name": name, "type": ctype, "slot": slot,
                      "portrait": portrait, "appearance": appearance})
    used = [c["slot"] for c in chars]
    if len(set(used)) != len(used):
        raise SystemExit("槽位号重复：%s（每张参考图占一个 image_N）" % sorted(used))
    tail = data.get("tail_frame")
    tail_slot = None
    if tail:
        tail_slot = _slot_value(tail.get("slot"), max(used) + 1, "tail_frame.slot")
        if tail_slot < 1:
            raise SystemExit("tail_frame.slot 必须从 1 起：%d" % tail_slot)
        if tail_slot in used:
            raise SystemExit("tail_frame.slot 与角色槽位冲突：%d" % tail_slot)
    beats = []
    for b in (data.get("beats") or []):
        beats.append({"time": str(b.get("time") or "<时间>").strip(),
                      "action": str(b.get("action") or "").strip(),
                      "active": [str(x).strip() for x in (b.get("active") or [])]})
    return chars, tail_slot, beats


def active_slots(chars, tail_slot, beat):
    """一拍里活跃锚定对象 = 该拍 active 点名的角色（缺省 = 全体）+ 尾帧（若该拍声明 carried_over）。"""
    if beat.get("active"):
        want = set(beat["active"])
        sel = [c for c in chars if c["name"] in want]
        missing = want - {c["name"] for c in sel}
        if missing:
            raise SystemExit("beat %s 点名了不存在的角色：%s" % (beat["time"], sorted(missing)))
    else:
        sel = list(chars)
    return sel


def render(chars, tail_slot, beats, project, lang):
    L = []
    total = len(chars) + (1 if tail_slot else 0)
    all_slots = [c["slot"] for c in chars] + ([tail_slot] if tail_slot else [])
    max_slot = max(all_slots) if all_slots else 0
    count_over = total > MAX_SLOTS                          # 计数超限 → C6 取舍（先撤侧面图）
    range_over = (not count_over) and max_slot > MAX_SLOTS  # 号码越界 → 重新编号（v0.17.0 返修 P2-1）
    zh = lang in ("zh", "both")
    en = lang in ("en", "both")

    # ---------- ④ 先算槽位（超限警告放最前，取舍决定往下所有 图片N 的编号） ----------
    L.append("# ===== 槽位预算核算（image_1..image_%d）=====" % MAX_SLOTS if zh
             else "# ===== Slot budget (image_1..image_%d) =====" % MAX_SLOTS)
    if zh:
        L.append("总槽位：%d 定妆/参考 + %s = **%d / %d**%s" % (
            len(chars), ("1 尾帧" if tail_slot else "0 尾帧"), total, MAX_SLOTS,
            ("——超限，见下方 C6 警告" if count_over else
             ("——槽位号越界（最大 image_%d > image_%d），见下方 C6 警告" % (max_slot, MAX_SLOTS)
              if range_over else "——在预算内"))))
        over_detail = []
        if tail_slot:
            over_detail.append("尾帧 image_%d" % tail_slot)
        L.append("分布：" + "；".join("image_%d=%s（%s/%s）" % (
            c["slot"], c["name"], TYPE_TABLE[c["type"]][0], c["portrait"]) for c in chars)
            + (("；" + "；".join(over_detail)) if over_detail else ""))
    else:
        L.append("Total slots: %d references + %s = **%d / %d**%s" % (
            len(chars), ("1 tail frame" if tail_slot else "0 tail frames"), total, MAX_SLOTS,
            (" — OVER BUDGET, see the C6 warning below" if count_over else
             (" — SLOT NUMBER OUT OF RANGE (max image_%d > image_%d), see the C6 warning below" % (max_slot, MAX_SLOTS)
              if range_over else " — within budget"))))
    sides = [c for c in chars if c["portrait"] == "side"]
    if range_over:
        # 槽位号越界（计数在预算内但 max(slot) > image_10 硬限）：重新编号即可救回，撤图非必须、
        # 需撤仍按 C6 先撤侧面（v0.17.0 返修 P2-1：旧版只比计数不比号码，slot:11 单角色报「1/10 在预算内」）
        L.append("")
        if zh:
            L.append("**C6 越界警告**：清单共 %d 个槽位在预算内，但最大槽位号 image_%d 超出平台硬限 image_%d"
                     "（平台槽位只到 image_%d）。把全部槽位重新编号为连续 image_1..M（M ≤ %d）；"
                     "若槽位紧张需撤图，按 C6 先撤侧面图、正面定妆永不撤 [UNVERIFIED—待探针验证]。"
                     % (total, max_slot, MAX_SLOTS, MAX_SLOTS, MAX_SLOTS))
        else:
            L.append("**C6 out-of-range warning**: %d slot(s) within budget, but the largest slot number image_%d "
                     "exceeds the platform hard limit image_%d (slots only go up to image_%d). Renumber every slot "
                     "contiguously image_1..M (M <= %d); if slots are tight, drop side views first per C6 — "
                     "frontal portraits are never dropped [UNVERIFIED — pending 3s probe]."
                     % (total, max_slot, MAX_SLOTS, MAX_SLOTS, MAX_SLOTS))
    elif count_over:
        need = total - MAX_SLOTS
        droppable = sides[:]          # C6：只撤侧面，正面永不撤
        L.append("")
        if zh:
            L.append("**C6 超限警告**：超出 %d 个槽位。%s。" % (need, DROP_ORDER_NOTE_ZH))
        else:
            L.append("**C6 over-budget warning**: %d slot(s) over. %s." % (need, DROP_ORDER_NOTE_EN))
        if droppable:
            drop = droppable[:need] if need <= len(droppable) else droppable
            if zh:
                L.append("建议撤销清单（按 C6 顺序，只撤侧面）：" +
                         "；".join("image_%d=%s（side）" % (c["slot"], c["name"]) for c in drop))
                if need > len(droppable):
                    L.append("**撤完全部侧面图仍缺 %d 个槽位**——正面定妆永不撤：停下减场景图/尾帧或减人，"
                             "不要自行撤正面 [UNVERIFIED—待探针验证]" % (need - len(droppable)))
                L.append("注意：撤销后剩余参考图必须**重新编号**（image_1..M 连续），本文件全部「图片N」引用随新编号重写。")
            else:
                L.append("Suggested drop list (C6 order, side views only): " +
                         "; ".join("image_%d=%s (side)" % (c["slot"], c["name"]) for c in drop))
                if need > len(droppable):
                    L.append(("**Still %d slot(s) short after dropping every side view** — frontal portraits "
                              "are never dropped: stop and cut scene images / the tail frame / cast instead."
                              % (need - len(droppable))))
                L.append("Note: after withdrawal the remaining references must be **renumbered** "
                         "(contiguous image_1..M); every 图片N reference in this file must be rewritten.")
        else:
            if zh:
                L.append("清单里没有可撤的侧面图（正面定妆永不撤）：停下减场景图/尾帧或减人。")
            else:
                L.append("No side-view portraits to drop (frontal portraits are never dropped): "
                         "stop and cut scene images / the tail frame / cast instead.")
    elif sides:
        if zh:
            L.append("侧面图在位：%s（可选升级；槽位紧张时按 C6 先撤）。" %
                     "；".join("image_%d=%s" % (c["slot"], c["name"]) for c in sides))
        else:
            L.append("Side views present: %s (optional upgrade; first to drop per C6 when tight)." %
                     ", ".join("image_%d=%s" % (c["slot"], c["name"]) for c in sides))
    L.append("")

    # ---------- ① ACTIVE REFERENCES ----------
    if zh:
        L.append("## ① ACTIVE REFERENCES（素材职责声明，逐条以 100% 一致保留句收尾）")
        for c in chars:
            kind = {"frontal": "正面定妆照", "side": "侧面定妆照（可选升级）"}[c["portrait"]] if c["type"] == "face" \
                else {"product": "多角度包装/产品参考照", "scene": "环境参考图", "nonhuman": "多角度主体参考照"}[c["type"]]
            L.append("- 图片%d=%s（%s，%s）——生成中与图片%d 保持 100%% 一致。" % (c["slot"], c["name"], TYPE_TABLE[c["type"]][0], kind, c["slot"]))
        if tail_slot:
            L.append("- 图片%d=上一镜末帧画面（只提供场景、座次、光线和位置，**不作为身份依据**；身份以各人定妆照为准）。" % tail_slot)
        L.append("")
    if en:
        L.append("## ① ACTIVE REFERENCES (one duty statement per slot, each ending with a 100%-match preservation clause)")
        for c in chars:
            kind = {"frontal": "frontal character sheet", "side": "side view (optional upgrade)"}[c["portrait"]] if c["type"] == "face" \
                else {"product": "multi-angle packaging shots", "scene": "environment still",
                      "nonhuman": "multi-angle subject reference shots"}[c["type"]]
            L.append("- image_%d=%s (%s: %s) — keep 100%% identical with image_%d throughout." % (c["slot"], c["name"], TYPE_TABLE_EN[c["type"]][0], kind, c["slot"]))
        if tail_slot:
            L.append("- image_%d=previous segment's final frame (scene / seating / lighting / positions only, "
                     "**not an identity source**; identity stays with the character sheets)." % tail_slot)
        L.append("")

    # ---------- ② 绑定句（§2 层1：外貌未给就不写；给了逐项一致） ----------
    if zh:
        L.append("## ② 身份绑定句（每个角色一句，全项目每次生成逐字保持不变）")
        for c in chars:
            if c["appearance"]:
                # 给了外貌：逐项写全（写了就必须和定妆照逐项一致 [FIELD 12-30]）
                L.append("图片%d=%s：%s。保持图片%d相同的%s。" % (
                    c["slot"], c["name"], "、".join(c["appearance"]), c["slot"], TYPE_TABLE[c["type"]][1]))
            else:
                # 未给外貌：不写外貌（§2 层1 口径）
                L.append("图片%d=%s。保持图片%d相同的%s。" % (
                    c["slot"], c["name"], c["slot"], TYPE_TABLE[c["type"]][1]))
        if tail_slot:
            L.append("图片%d=上一镜末帧画面：本镜的场景、座次、光线与人物位置从图片%d的画面直接开始；"
                     "人物面容、发型、服装以图片1..%d 为准，图片%d 只提供场景、座次、光线和位置，不作为身份依据。"
                     % (tail_slot, tail_slot, max(c["slot"] for c in chars), tail_slot))
        L.append("")
    if en:
        L.append("## ② Identity binding sentences (one per character, verbatim across every generation)")
        for c in chars:
            keep = TYPE_TABLE_EN[c["type"]][1]
            if c["appearance"]:
                L.append("image_%d=%s: %s. Keep the same %s as image_%d (appearance text written = must match "
                         "the canonical photo item by item [FIELD 12-30])." % (
                             c["slot"], c["name"], ", ".join(c["appearance"]), keep, c["slot"]))
            else:
                L.append("image_%d=%s. Keep the same %s as image_%d (no appearance text written)." % (
                    c["slot"], c["name"], keep, c["slot"]))
        L.append("")

    # ---------- ③ 每拍 IDENTITY RE-ANCHORS（四分型模板） ----------
    if zh:
        L.append("## ③ IDENTITY RE-ANCHORS（逐拍锚定句，紧跟该拍主动作；identity re-anchors 永不删）")
    else:
        L.append("## ③ IDENTITY RE-ANCHORS (one anchor sentence per active slot inside every beat; never dropped)")
    if beats:
        for b in beats:
            sel = active_slots(chars, tail_slot, b)
            act = b["action"] or "<动作/台词>"
            for c in sel:
                if zh:
                    L.append("- %s：图片%d（%s，%s）%s" % (
                        b["time"], c["slot"], c["name"], TYPE_TABLE[c["type"]][2], act))
                else:
                    L.append("- %s: image_%d (%s, keep the same %s) %s" % (
                        b["time"], c["slot"], c["name"], TYPE_TABLE_EN[c["type"]][1], act))
            if tail_slot and b.get("tail_carried"):
                if zh:
                    L.append("- %s：图片%d（上一镜末帧，场景座次光线位置从图片%d直接开始，不作身份依据）%s" % (
                        b["time"], tail_slot, tail_slot, act))
                else:
                    L.append("- %s: image_%d (previous tail frame: continue scene/seating/lighting/positions, not an identity source) %s" % (
                        b["time"], tail_slot, act))
    else:
        # 无节拍表：给每个素材位一条模板句（占位），提醒逐拍套用
        for c in chars:
            if zh:
                L.append("- <时间>：图片%d（%s，%s）<动作/台词>" % (c["slot"], c["name"], TYPE_TABLE[c["type"]][2]))
            else:
                L.append("- <time>: image_%d (%s, keep the same %s) <action>" % (c["slot"], c["name"], TYPE_TABLE_EN[c["type"]][1]))
        if zh:
            L.append("（清单未给 beats——以上为各素材位的模板句；逐拍换 <时间>/<动作>，每拍每活跃素材位一句。）")
        else:
            L.append("(no beats in the manifest — template lines above; one per active slot per beat.)")
    L.append("")

    # ---------- ⑤ Rule 0 合规声明 ----------
    rule0_zh = ("Rule 0 合规声明：本清单全部参考图仅供 `omni_ref_video` 参考图槽（--image，image_1..image_%d）接线；"
                "**严禁**传入 first_image / keyframe_*（image_to_video）——提交前核对日志「提交 inputs」行，"
                "全部参考图必须列在 image_N 下。" % MAX_SLOTS)
    rule0_en = ("Rule 0 compliance: every reference in this manifest wires ONLY into `omni_ref_video` "
                "reference-image slots (--image, image_1..image_%d); NEVER into first_image / keyframe_* "
                "(image_to_video). Before submitting, verify the log's 「提交 inputs」 line lists every "
                "reference under image_N." % MAX_SLOTS)
    L.append("## ⑤ Rule 0" if not zh else "## ⑤ Rule 0 合规声明")
    if zh:
        L.append(rule0_zh)
    if en:
        L.append(rule0_en)
    if project:
        L.append("")
        L.append("（项目：%s）" % project if zh else "(project: %s)" % project)
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser(description="角色清单 → 身份锁块（ACTIVE REFERENCES / 绑定句 / 逐拍锚定 / 槽位核算 / Rule 0）")
    ap.add_argument("manifest", help="角色清单 JSON（或 .yaml/.yml，需 PyYAML）")
    ap.add_argument("--lang", choices=("both", "zh", "en"), default="both", help="输出语言，默认双语")
    ap.add_argument("--out", default=None, help="写入文件（默认 stdout）")
    args = ap.parse_args()

    data = load_manifest(args.manifest)
    chars, tail_slot, beats = normalize(data)
    text = render(chars, tail_slot, beats, data.get("project"), args.lang)
    all_slots = [c["slot"] for c in chars] + ([tail_slot] if tail_slot else [])
    over = len(chars) + (1 if tail_slot else 0) > MAX_SLOTS or bool(all_slots) and max(all_slots) > MAX_SLOTS
    if over:
        print("WARNING: 槽位超限或槽位号越界——C6 警告已写入输出（计数超限先撤侧面图；号码越界重新编号）。",
              file=sys.stderr)
    if args.out:
        with open(args.out, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        print("written:", args.out, file=sys.stderr)
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
