#!/bin/bash
# slim_history.sh（第270回 B08）: Git の履歴の整理。④の history_slim.yml から手動で使う
#
# 使い方: bash slim_history.sh <dry-run|execute|restore> <リモートの前半（例 https://x-access-token:***@github.com/GniusMX）> <リポジトリ名> [残す期間の始まり YYYY-MM-DD（空なら最新だけ）] [restore の印]
#   環境変数: DEL_OTHERS=true … execute のとき main 以外のブランチも消す（既定 false。消さないと GitHub の容量は減らない）
#             CHUNK … アーカイブへ分けて送るときの、1回のコミットの数（既定は全体の 1/8。GitHub の1回の push の上限 2 GB を超えないため）
#             SLIM_TEST_HOOK … 試験用（本番の force push の直前に実行するコマンド）
#
# 流れ
#   1. 写し: 本番の全部の参照を mirror で取る（main の SHA を OLD として控える）
#   2. アーカイブ: 非公開のリポジトリ <名前>-archive へ、全部のブランチとタグを refs/archive/<日時>/... として送る（消さない・上書きしない・force しない）
#      初めてのときは、ブランチとタグをそのままの名前でも送る（画面で見られるように）。送った後、全部の参照の SHA が一致するかを確かめる
#   3. 要約: 始まりより前を「その時点の全ファイル」の1コミットにまとめ、以後は中身（木）をそのまま親だけ付け替える。始まりが空なら最新の1コミットだけ
#      確かめ: 残したコミットの木の hash が全部一致・最新の木が一致・fsck
#   4. 大きさ: 元と要約後（gc の後）を比べる
#   5. execute のときだけ: --force-with-lease（OLD のままのときだけ置き換える。誰かが先に保存していたら何もしない）で main を置き換える
#   6. 確かめ: 本番の main が新しい SHA・その木が元の木と同じ
#   restore: アーカイブの refs/archive/<印>/heads/main を、本番の main に戻す（--force-with-lease）
# ログ: ④は公開リポジトリなので、ファイルの名前・コミットの文・データの中身は出さない（SHA・数・大きさだけ）
set -euo pipefail
MODE=$1; BASE=$2; REPO=$3; SINCE=${4:-}; RSTAMP=${5:-}
ORIGIN="$BASE/$REPO.git"; ARCH="$BASE/$REPO-archive.git"
W=${WORKDIR:-$PWD/slim_work}; rm -rf "$W"; mkdir -p "$W"; cd "$W"
out() { echo "$*"; if [ -n "${GITHUB_STEP_SUMMARY:-}" ]; then echo "$*" >> "$GITHUB_STEP_SUMMARY"; fi; }
fail() { echo "::error::$*"; out "★止めました: $*"; exit 2; }
kib() { git -C "$1" count-objects -v | awk '/^size:|^size-pack:/{s+=$2} END{printf "%d", s}'; }
mib() { awk -v k="$1" 'BEGIN{printf "%.1f", k/1024}'; }

git ls-remote "$ARCH" >/dev/null 2>&1 || fail "アーカイブのリポジトリ $REPO-archive に届きません。先に非公開で作り、GHA_PAT にそのリポジトリの書き込みの権限を付けてください"
out "## 履歴の整理（B08）: $REPO・$MODE"

if [ "$MODE" = restore ]; then
  [ -n "$RSTAMP" ] || fail "restore には、戻す印（refs/archive/<印>）が要ります"
  git init -q --bare r.git
  git -C r.git fetch -q "$ARCH" "refs/archive/$RSTAMP/heads/main:refs/heads/restore" || fail "アーカイブに refs/archive/$RSTAMP/heads/main がありません"
  OLD=$(git ls-remote "$ORIGIN" refs/heads/main | cut -f1); R=$(git -C r.git rev-parse refs/heads/restore)
  ${SLIM_TEST_HOOK:-true}
  git -C r.git push -q --force-with-lease="refs/heads/main:$OLD" "$ORIGIN" "refs/heads/restore:refs/heads/main" || fail "本番の main が途中で変わったので、戻しませんでした（もう一度実行してください）"
  NOW=$(git ls-remote "$ORIGIN" refs/heads/main | cut -f1)
  [ "$NOW" = "$R" ] || fail "戻した後の main が違います"
  out "- 元に戻しました: main ${OLD:0:8} → ${R:0:8}（アーカイブ $RSTAMP の main）"
  exit 0
fi

# 1. 写し
git clone -q --mirror "$ORIGIN" src.git
OLD=$(git -C src.git rev-parse refs/heads/main); OLDTREE=$(git -C src.git rev-parse "$OLD^{tree}")
NC=$(git -C src.git rev-list --count "$OLD"); HEADS=$(git -C src.git for-each-ref --format='%(refname)' refs/heads refs/tags | wc -l)
out "- 1. 写し: main ${OLD:0:8}・コミット $NC・ブランチとタグ $HEADS"

# 2. アーカイブ（消さない・上書きしない）
STAMP=$(date -u +%Y%m%dT%H%M%SZ)-${OLD:0:8}   # 印: 日時＋元の main の SHA の頭（同じ秒に2回動いても重ならない）
NARCH=$(git ls-remote "$ARCH" | wc -l)
N=$(git -C src.git rev-list --first-parent --count "$OLD"); CH=${CHUNK:-$(( (N + 7) / 8 ))}; [ "$CH" -ge 1 ] || CH=1
i=0
for c in $(git -C src.git rev-list --first-parent --reverse "$OLD" | awk -v ch="$CH" 'NR % ch == 0'); do
  i=$((i+1)); git -C src.git push -q "$ARCH" "$c:refs/archive/$STAMP/partial" || fail "アーカイブへの送信（分けた $i 回目）に失敗"
done
git -C src.git push -q "$ARCH" "refs/heads/*:refs/archive/$STAMP/heads/*" || fail "アーカイブへのブランチの送信に失敗"
if [ -n "$(git -C src.git for-each-ref refs/tags)" ]; then git -C src.git push -q "$ARCH" "refs/tags/*:refs/archive/$STAMP/tags/*" || fail "アーカイブへのタグの送信に失敗"; fi
git -C src.git push -q "$ARCH" ":refs/archive/$STAMP/partial" 2>/dev/null || true
if [ "$NARCH" = 0 ]; then git -C src.git push -q "$ARCH" "refs/heads/*:refs/heads/*" || true; fi
bad=0
while read -r sha ref; do
  a=$(git ls-remote "$ARCH" "refs/archive/$STAMP/${ref#refs/}" | cut -f1)
  [ "$a" = "$sha" ] || bad=$((bad+1))
done < <(git -C src.git for-each-ref --format='%(objectname) %(refname)' refs/heads refs/tags)
[ "$bad" = 0 ] || fail "アーカイブの参照が $bad 個一致しません"
out "- 2. アーカイブ: $REPO-archive の refs/archive/$STAMP に全部の参照を保存（$i 回に分けて送信）・SHA は全部一致（この印 $STAMP で元に戻せます）"

# 3. 要約
if [ -z "$SINCE" ]; then
  C=$OLD; KEEP=""
else
  C=$(git -C src.git rev-list -1 --first-parent --before="$SINCE 00:00:00 +0000" "$OLD" || true)
  [ -n "$C" ] || fail "$SINCE より前のコミットがありません"
  KEEP=$(git -C src.git rev-list --reverse --topo-order "$C..$OLD")
fi
NOLD=$(git -C src.git rev-list --count "$C")
CD=$(git -C src.git log -1 --format=%cI "$C")
ROOT=$(GIT_AUTHOR_NAME=archive GIT_AUTHOR_EMAIL=archive@users.noreply.github.com GIT_COMMITTER_NAME=archive GIT_COMMITTER_EMAIL=archive@users.noreply.github.com \
  GIT_AUTHOR_DATE="$CD" GIT_COMMITTER_DATE="$CD" \
  git -C src.git commit-tree "$C^{tree}" -m "履歴の要約（第270回 B08）: ${C:0:12} までの $NOLD 回のコミットを、その時点の全ファイルの1つにまとめた。元の履歴は $REPO-archive の refs/archive/$STAMP にある")
declare -A MAP; MAP[$C]=$ROOT; NK=0
for c in $KEEP; do
  ps=""; for p in $(git -C src.git log -1 --format=%P "$c"); do np=${MAP[$p]:-$ROOT}; case " $ps " in *" -p $np "*) ;; *) ps="$ps -p $np";; esac; done
  IFS=$'\x1f' read -r an ae ad cn ce cd < <(git -C src.git log -1 --format=$'%an\x1f%ae\x1f%aI\x1f%cn\x1f%ce\x1f%cI' "$c")
  MAP[$c]=$(git -C src.git log -1 --format=%B "$c" | GIT_AUTHOR_NAME="$an" GIT_AUTHOR_EMAIL="$ae" GIT_AUTHOR_DATE="$ad" GIT_COMMITTER_NAME="$cn" GIT_COMMITTER_EMAIL="$ce" GIT_COMMITTER_DATE="$cd" git -C src.git commit-tree "$c^{tree}" $ps)
  NK=$((NK+1))
done
NEW=${MAP[$OLD]}
tb=0; for c in $KEEP; do [ "$(git -C src.git rev-parse "$c^{tree}")" = "$(git -C src.git rev-parse "${MAP[$c]}^{tree}")" ] || tb=$((tb+1)); done
[ "$tb" = 0 ] || fail "残したコミットの木が $tb 個一致しません"
[ "$(git -C src.git rev-parse "$NEW^{tree}")" = "$OLDTREE" ] || fail "最新の木が一致しません"
git -C src.git update-ref refs/slim/main "$NEW"
git init -q --bare slim.git; git -C slim.git fetch -q "$PWD/src.git" "refs/slim/main:refs/heads/main"
git -C slim.git fsck --no-progress >/dev/null 2>&1 || fail "要約した履歴の fsck に失敗"
out "- 3. 要約: まとめた $NOLD 回・残した $NK 回・新しい main ${NEW:0:8}・木の不一致 0・最新の木は元と同じ・fsck OK"

# 4. 大きさ
git -C slim.git gc -q --prune=now
KO=$(kib src.git); KN=$(kib slim.git)
out "- 4. 大きさ（Git のオブジェクト）: 元 $(mib "$KO") MiB → 要約後 $(mib "$KN") MiB"
OTHERS=$(git -C src.git for-each-ref --format='%(refname:short)' refs/heads | grep -vx main || true)
[ -z "$OTHERS" ] || out "- main 以外のブランチ: $(echo "$OTHERS" | wc -l) 個（消さないと、古い履歴が残り GitHub の容量は減りません。DEL_OTHERS=true で消せます。アーカイブには保存済み）"

if [ "$MODE" != execute ]; then out "- 試し実行（dry-run）なので、本番は変えていません"; exit 0; fi

# 5. 本番に反映
${SLIM_TEST_HOOK:-true}
git -C src.git push -q --force-with-lease="refs/heads/main:$OLD" "$ORIGIN" "refs/slim/main:refs/heads/main" || fail "本番の main が写しの後に変わっていたので、置き換えませんでした（データは無事。もう一度実行してください）"
if [ "${DEL_OTHERS:-false}" = true ] && [ -n "$OTHERS" ]; then
  for b in $OTHERS; do sha=$(git -C src.git rev-parse "refs/heads/$b"); git -C src.git push -q --force-with-lease="refs/heads/$b:$sha" "$ORIGIN" ":refs/heads/$b" || out "- ブランチ $b は消せませんでした"; done
fi
# 6. 確かめ
NOW=$(git ls-remote "$ORIGIN" refs/heads/main | cut -f1)
[ "$NOW" = "$NEW" ] || fail "置き換えた後の main が違います（$NOW）"
git init -q --bare chk.git; git -C chk.git fetch -q --depth 1 "$ORIGIN" refs/heads/main:refs/heads/main
[ "$(git -C chk.git rev-parse "main^{tree}")" = "$OLDTREE" ] || fail "置き換えた後の最新の木が元と違います"
out "- 5-6. 本番の main を ${OLD:0:8} → ${NEW:0:8} に置き換えました。最新のファイルは元と同じ（木が一致）。元に戻すときは mode=restore・印 $STAMP"
