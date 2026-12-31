#!/usr/bin/env bash
# kling40-workflow — 一条命令跑完全部机械前置检查（selfcheck，v0.13.0）
# 用法：bash tools/selfcheck.sh   —— 维护者回合 commit / push 之前手动跑；全绿才可 commit
#       （docs/release.md 发布步骤 ①；v0.13.0 起替代原拟 GitHub Action CI——CI 只能在 push 后跑，
#        对泄漏/内部痕迹类问题只能事后发现不能事前拦截，且单人节奏下拖慢发布。）
# 内容：
#   ① 冒烟套件（python tests/smoke_test.py，零网络零积分）
#   ② 泄漏 grep（大小写不敏感；环境无 PCRE 时回退 grep -E + grep -v 组合；
#      裸名/昵称族（公开账号 jacky510 白名单）/邮箱/内网主机名/内部卡号/本机路径；
#      v0.17.0 返修起追加泄漏⑤：红线 6 敏感串扫描，pattern 与 docs/release.md「泄露扫描命令」逐字节同步）
#   ③ 镜像清单一致性自检（docs/release.md「清单一致性自检」①② 两段，各 0 行为过）
# 坐标纪律：一律对当前 HEAD / 工作区态执行（docs/release.md 写死），不得拿历史 commit 跑。
# 本脚本自身是 tracked 文件：所有 pattern 用自排除写法（如 [j]cky、use[r]s），保证 grep 不自命中。
set -u
cd "$(dirname "$0")/.."
fail=0

echo "== [1/3] 冒烟套件：python tests/smoke_test.py（零网络零积分）=="
smoke_out=$(python tests/smoke_test.py 2>&1)
smoke_rc=$?
if [ "$smoke_rc" -eq 0 ] && printf '%s\n' "$smoke_out" | tail -n 1 | grep -q "ALL SMOKE TESTS PASS"; then
  legs=$(printf '%s\n' "$smoke_out" | grep -c '^PASS')
  echo "smoke: PASS（${legs} 腿，rc=0）"
else
  echo "smoke: FAIL（rc=${smoke_rc}）——末 20 行："
  printf '%s\n' "$smoke_out" | tail -n 20
  fail=1
fi

echo "== [2/3] 泄漏 grep（tracked 文件，大小写不敏感；jacky510 白名单）=="
if printf 'abc' | grep -qP 'a(?=b)' 2>/dev/null; then HAS_P=1; else HAS_P=0; fi
echo "（PCRE 可用性：$([ "$HAS_P" = 1 ] && echo "有，直跑 -P" || echo "无，回退 grep -E + grep -v 组合" )）"
BARE_P='j[a]cky(?!510)|j[a]ckie|j[a]ke|j[a]cks|j[a]ky|use[r]s[/\\]j[a]c|[a-z0-9._%+-]+@[a-z0-9-]+\.[a-z]{2,}'
BARE_E='j[a]cky|j[a]ckie|j[a]ke|j[a]cks|j[a]ky|use[r]s.j[a]c|[a-z0-9._%+-]+@[a-z0-9-]+\.[a-z]{2,}'
if [ "$HAS_P" = 1 ]; then
  if git grep -nIPi -- "$BARE_P"; then echo "泄漏②命中：裸名/昵称族/邮箱"; fail=1; else echo "裸名/昵称族/邮箱: 0 命中"; fi
else
  if git grep -nIiE -- "$BARE_E" | grep -viE -- 'j[a]cky510'; then echo "泄漏②命中（回退写法）：裸名/昵称族/邮箱"; fail=1; else echo "裸名/昵称族/邮箱（回退写法）: 0 命中"; fi
fi
if git grep -nIiE -- 'c:/use[r]s/|t_[0-9a-f]{6,}'; then echo "泄漏③命中：内部卡号/本机路径"; fail=1; else echo "内部卡号/本机路径: 0 命中"; fi
HN=${COMPUTERNAME:-${HOSTNAME:-}}
if [ -n "$HN" ]; then
  if git grep -nIiF -- "$HN"; then echo "泄漏④命中：内网主机名"; fail=1; else echo "内网主机名（${HN}）: 0 命中"; fi
else
  echo "内网主机名: 环境变量为空，跳过该行"
fi

# 泄漏⑤（v0.17.0 返修并入）：红线 6 敏感串扫描——pattern 串与 docs/release.md「泄露扫描命令」逐字节同步，
# 全部自排除写法（末字符 [x] 括号转义），故本文件不自命中；命中即红，零命中（grep rc=1）通过。
# 官方快照目录豁免同 release.md。此腿防「泄漏 grep 只盖裸名/卡号/主机名、红线 6 命中漏网」复发。
RL6_PAT='年[会]|真英[雄]|年终评[选]|安[检]|办公[楼]|SEAGA[TE]|金色长卷[发]|锁子[甲]|方框眼[镜]|I can do this all da[y]|今天评年度真英[雄]|V[P][^a-zA-Z]|DEV[1][^0-9]|five characte[r]s|the other four portrait[s]|four unanchored face[s]|\bTho[r]\b|\bIron Ma[n]\b|\bCaptain Ameri[c]a\b|\bBlack Wido[w]\b|\bWand[a]\b|\bLok[i]\b'
git grep -n -I -i -E -- "$RL6_PAT" -- . ':!docs/official-snapshots'
rl6_rc=$?
if [ "$rl6_rc" -eq 0 ]; then
  echo "泄漏⑤命中：红线 6 敏感串（命中行见上）——改写为通用示例后复扫"
  fail=1
elif [ "$rl6_rc" -eq 1 ]; then
  echo "红线 6 敏感串: 0 命中"
else
  echo "泄漏⑤：扫描命令异常（rc=$rl6_rc）"
  fail=1
fi

echo "== [3/3] 镜像清单一致性自检（docs/release.md「清单一致性自检」①②）=="
out1=$(git ls-files | grep -v '^docs/' | grep -vE '^(\.gitignore|AGENTS\.md|CLAUDE\.md|SKILL\.md|README\.md|README\.zh-CN\.md|CHANGELOG\.md|LICENSE|ROADMAP\.md|ROADMAP\.zh-CN\.md|assets/banner-(en|zh)\.gif|tools/|fonts/|templates/|tests/)')
if [ -n "$out1" ]; then
  echo "清单① 红：docs/ 外存在不在正名清单内的 tracked 文件："
  printf '%s\n' "$out1"
  fail=1
else
  echo "清单①: PASS（0 行）"
fi
out2=$(git ls-files docs | grep -vE '^(docs/release-notes-v[0-9.]+\.md|docs/release\.md|docs/official-snapshots/fetch\.sh)$')
if [ -n "$out2" ]; then
  echo "清单② 红：docs/ 内存在不允许入库的 tracked 文件："
  printf '%s\n' "$out2"
  fail=1
else
  echo "清单②: PASS（0 行）"
fi

echo ""
if [ "$fail" -eq 0 ]; then
  echo "SELFCHECK: ALL GREEN（全绿，可 commit）"
  exit 0
else
  echo "SELFCHECK: FAIL（存在红项，见上方输出；修完再 commit）"
  exit 1
fi
