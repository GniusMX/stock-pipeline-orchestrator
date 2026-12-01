#!/usr/bin/env bash
# summary.sh（第269回 A06）: timings.tsv を実行の画面（Summary）に表で出す
f="${RUNNER_TEMP:-/tmp}/timings.tsv"; [ -f "$f" ] || exit 0
{
  echo "### 区間ごとの所要時間（第269回 A06）"
  echo ""; echo "| 区間 | 秒 | 終了コード |"; echo "|---|---:|---:|"
  awk -F'\t' '{printf "| %s | %s | %s |\n", $1, $2, $3; s+=$2} END{printf "| 合計（記録した区間） | %.1f | |\n", s}' "$f"
} >> "${GITHUB_STEP_SUMMARY:-/dev/stdout}"
