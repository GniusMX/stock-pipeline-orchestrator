#!/usr/bin/env bash
# git_safe_push.sh（第269回 A02）: 決めたファイルだけを保存し、他の更新と重なっても新しいデータを上書きしない push
#
# 使い方:
#   bash git_safe_push.sh <リポジトリのフォルダ> "<コミットの文>" -- <保存するパス...>
#     パスに "." を渡すと、そのリポジトリの変更を全部（__pycache__・*.pyc は除く）
#
# 終了コード:
#   0  保存した、または変更が無かった
#   10 GitHub 側に、同じファイルへの新しい更新があった。上書きせずに止めた（呼び出し側が取り直して、やり直す）
#   11 GitHub 側の履歴が書き換えられていた（自分の取得元が祖先に無い）。何もせずに止めた
#   1  そのほかの失敗（push が続けて失敗した など）
#
# 方針
#   - force push はしない。git pull --rebase -X theirs（自分の版で機械的に上書き）も使わない。
#   - push が拒否されたら GitHub 側の更新を取り、取得元（clone した時点）からの変更のファイルを調べる。
#       自分の変更と重ならない → rebase（-X なし）して push。重なる → 10 で止める。
#   - 待ちは指数的（2・4・8・16・32秒＋ゆらぎ）。最大6回。
#   - 浅い clone（--depth 1）でも動く（相手の新しいコミットは取得元の上に積まれているため）。
#   - 取得元のコミット（SAFE_PUSH_BASE で上書き可）・自分のコミット・相手の最新を、ログに1行で残す。
set -u
dir="$1"; msg="$2"; shift 2
[ "${1:-}" = "--" ] && shift
[ "$#" -ge 1 ] || { echo "safe_push: 保存するパスがありません"; exit 1; }
cd "$dir" || exit 1
branch="${SAFE_PUSH_BRANCH:-main}"
git config user.name >/dev/null 2>&1 || git config user.name "github-actions[bot]"
git config user.email >/dev/null 2>&1 || git config user.email "github-actions[bot]@users.noreply.github.com"
base="${SAFE_PUSH_BASE:-$(git rev-parse HEAD)}"

# 1. 決めたパスだけを保存の対象にする（存在しないパスは飛ばす）
for p in "$@"; do
  if [ "$p" = "." ]; then
    git add -A .
  elif [ -e "$p" ] || git ls-files --error-unmatch -- "$p" >/dev/null 2>&1; then
    git add -A -- "$p"
  fi
done
# Python の一時ファイル（__pycache__・*.pyc）は、足す・変える・消すのどれも保存しない（③で追跡中の a5_ml.cpython-310.pyc もそのまま残る）
git diff --cached --name-only | grep -E '(^|/)__pycache__/|\.pyc$' | while read -r f; do git reset -q -- "$f" 2>/dev/null || true; done
if git diff --cached --quiet; then
  echo "safe_push: 変更なし（保存しません）"
  exit 0
fi
mine=$(git diff --cached --name-only | sort -u)
git commit -q -m "$msg" || { echo "safe_push: commit に失敗"; exit 1; }
# 保存の対象外の変更（作業用に取ったファイルなど）は捨てる（rebase の妨げになるため。保存の対象は上でコミット済み）
git checkout -q -- . 2>/dev/null || true

for i in 1 2 3 4 5 6; do
  if git push -q origin "HEAD:${branch}" 2>/tmp/safe_push_err.txt; then
    echo "safe_push: 保存しました（取得元 ${base:0:8} → $(git rev-parse --short HEAD)、${i}回目）"
    exit 0
  fi
  echo "safe_push: push が拒否されました（${i}回目）: $(tr '\n' ' ' </tmp/safe_push_err.txt | cut -c1-160)"
  if ! git fetch -q origin "$branch"; then
    sleep $(( (1 << i) + RANDOM % 3 )); continue
  fi
  remote=$(git rev-parse FETCH_HEAD)
  # 取得元が相手の祖先か（浅い clone で足りなければ深くする）
  if ! git merge-base --is-ancestor "$base" "$remote" 2>/dev/null; then
    git fetch -q --deepen=200 origin "$branch" 2>/dev/null || true
    if ! git merge-base --is-ancestor "$base" "$remote" 2>/dev/null; then
      echo "safe_push: 取得元 ${base:0:8} が GitHub 側の履歴に見つかりません（履歴の書き換え?）。何もせずに止めます"
      git reset -q --soft "$base" 2>/dev/null || true
      exit 11
    fi
  fi
  theirs=$(git diff --name-only "$base" "$remote" | sort -u)
  overlap=$(comm -12 <(echo "$mine") <(echo "$theirs") | grep -v '^$' || true)
  if [ -n "$overlap" ]; then
    echo "safe_push: 同じファイルに GitHub 側の新しい更新があります。上書きしません: $(echo "$overlap" | head -5 | tr '\n' ' ')"
    echo "safe_push: GitHub 側 ${remote:0:8}（取得元 ${base:0:8} から $(git rev-list --count "$base".."$remote") コミット）"
    exit 10
  fi
  if ! git rebase -q "$remote" >/dev/null 2>&1; then
    git rebase --abort >/dev/null 2>&1 || true
    echo "safe_push: rebase できませんでした。上書きしません"
    exit 10
  fi
  echo "safe_push: 別のファイルの更新（$(echo "$theirs" | grep -c .)件）の上に積み直しました。待って再送します"
  sleep $(( (1 << i) + RANDOM % 3 ))
done
echo "safe_push: 6回続けて失敗しました"
exit 1
