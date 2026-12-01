#!/usr/bin/env bash
# timed.sh（第269回 A06）: コマンドの所要時間を記録する。使い方: bash timed.sh <区間の名前> -- <コマンド...>
#   記録は $RUNNER_TEMP/timings.tsv（区間・秒・終了コード）。最後に summary.sh が実行の画面（Summary）に表で出す。ログは1行だけ増える
label="$1"; shift; [ "${1:-}" = "--" ] && shift
t0=$(date +%s.%N)
"$@"; rc=$?
t1=$(date +%s.%N)
sec=$(awk -v a="$t0" -v b="$t1" 'BEGIN{printf "%.1f", b-a}')
printf '%s\t%s\t%s\n' "$label" "$sec" "$rc" >> "${RUNNER_TEMP:-/tmp}/timings.tsv"
echo "⏱ ${label}: ${sec}秒（終了コード ${rc}）"
exit $rc
