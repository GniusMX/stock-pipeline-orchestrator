# b04_store.py（第270回 B04・B04b）: 保存の直前に、CSV の「意味のない変化」を前の版の値に戻して、Git の履歴が太るのを止める
#
# なぜ: ①②③の CSV は、実行のたびにほぼ全行が書き換わっていた（第269回の実測。直近30日の①の139回の更新のうち、新しい日足が増えたのは21回だけ）。
#   (a) B04 : 時刻の列（DataCollectedAt・ParamCalculatedAt・EngineEvaluatedAt など、名前が At で終わる列）を全行に同じ値で書く
#   (b) B04b: Yahoo の過去の調整後の値が、取得のたびに相対 2.5e-6 まで揺れる（本当の改定〈配当の調整など〉は 1e-4 より大きい）
#
# 何をするか（1つの CSV について、前の版 = Git の HEAD の版と比べる）
#   B04b（--rel を付けたときだけ）: 同じ日付の行・同じ列で、数値どうしの相対差が rel 以下なら、前の版の文字のままにする
#   B04 : 時刻の列以外が前の版と同じ行は、時刻の列も前の版のままにする。最終行は必ず今の値（③が読むのは最終行の時刻だけ）
#   それ以外（新しい行・消えた行・列の追加・rel より大きな変化）は、今回の値をそのまま書く
#
# 守ること
#   - 行・列・順序・数値の書式は、今回の CSV のまま（前の版の値に戻すのは、その1マスの文字だけ）
#   - 読み書きで元と同じバイトに戻らない CSV、日付の列が無い・重複する CSV、前の版が無い CSV は、何もしない
#   - 自己点検: 出力の各マスが「今回の値」か「前の版の値（時刻の列、または相対差 rel 以下）」のどちらかで、最終行は今回の値と同じ。違えば何もしない
#   - restore: 時刻の列を最終行の値で埋めると、従来の形（全行が同じ時刻）に戻る（②③の CSV。①の一部の CSV は行ごとの時刻なので対象外）
#
# 使い方
#   python b04_store.py apply <リポジトリ> [--rel 1e-5] [--changed | <ファイル> ...]
#       --changed: HEAD から変わった追跡中の CSV を全部（①向け）。ファイルを並べたときはそれだけ（②③向け）
#   python b04_store.py restore <入力.csv> <出力.csv>
import io
import os
import subprocess
import sys

import numpy as np
import pandas as pd

KEYS = ("Date", "DATE", "Datetime")   # Datetime は①の分足（intraday/）


def _read(b):
    return pd.read_csv(io.BytesIO(b), dtype=str, keep_default_na=False)


def _write(df):
    return df.to_csv(index=False, lineterminator="\n").encode()


def ts_columns(cols):
    return [c for c in cols if str(c).endswith("At")]


def compact_bytes(prev_b, new_b, rel=None):
    """戻り値: (出力のバイト, 状態の文字, 数の辞書)"""
    st = {"cells_kept": 0, "ts_rows_kept": 0, "rows": 0}
    if not prev_b:
        return new_b, "no_prev", st
    try:
        N = _read(new_b)
    except Exception:
        return new_b, "skip_unreadable", st
    if _write(N) != new_b:
        return new_b, "skip_roundtrip", st
    try:
        P = _read(prev_b)
    except Exception:
        return new_b, "skip_prev_unreadable", st
    key = next((k for k in KEYS if k in N.columns), None)
    if key is None or key not in P.columns or N[key].duplicated().any() or P[key].duplicated().any():
        return new_b, "skip_shape", st
    if list(N.columns) != list(P.columns):
        return new_b, "skip_columns_changed", st
    st["rows"] = len(N)
    if len(N) == 0:
        return new_b, "skip_empty", st
    ts = ts_columns(N.columns)
    body = [c for c in N.columns if c not in ts and c != key]
    Pm = P.set_index(key)
    hit = N[key].isin(Pm.index).values
    idx = N.loc[hit, key].values
    X = N.copy()
    kept_mask = {}
    if rel is not None and hit.any():
        for c in body:
            a = N.loc[hit, c].values                       # 今回の文字
            b = Pm.loc[idx, c].values                      # 前の版の文字
            diff = a != b
            if not diff.any():
                continue
            na = pd.to_numeric(pd.Series(a), errors="coerce").values
            nb = pd.to_numeric(pd.Series(b), errors="coerce").values
            with np.errstate(all="ignore"):
                ok = diff & np.isfinite(na) & np.isfinite(nb) & (np.abs(na - nb) <= rel * np.abs(nb))
            if ok.any():
                rows = np.flatnonzero(hit)[ok]
                X.loc[X.index[rows], c] = b[ok]
                kept_mask[c] = rows
                st["cells_kept"] += int(ok.sum())
    if ts and hit.any():
        same = np.ones(int(hit.sum()), dtype=bool)
        for c in body:
            same &= X.loc[hit, c].values == Pm.loc[idx, c].values
        rows = np.flatnonzero(hit)[same]
        rows = rows[rows != len(X) - 1]                    # 最終行は必ず今回の値
        if len(rows):
            ridx = X.index[rows]; pidx = X.loc[ridx, key].values
            for c in ts:
                X.loc[ridx, c] = Pm.loc[pidx, c].values
            st["ts_rows_kept"] = int(len(rows))
    # 最終行の値は必ず今回のもの（B04b でも最終行は戻さない: 当日の暫定→確定の小さな差も、そのまま書く）
    last = len(X) - 1
    for c in N.columns:
        X.iat[last, X.columns.get_loc(c)] = N.iat[last, N.columns.get_loc(c)]
    out = _write(X)
    # 自己点検
    if not _selfcheck(N, X, Pm, key, ts, rel):
        return new_b, "skip_selfcheck", st
    if out == new_b:
        return new_b, "unchanged", st
    return out, "compacted", st


def _selfcheck(N, X, Pm, key, ts, rel):
    if list(N.columns) != list(X.columns) or len(N) != len(X) or (N[key].values != X[key].values).any():
        return False
    if (N.iloc[-1].values != X.iloc[-1].values).any():
        return False
    hit = N[key].isin(Pm.index).values
    for c in N.columns:
        d = N[c].values != X[c].values
        if not d.any():
            continue
        if (d & ~hit).any():
            return False
        rows = np.flatnonzero(d)
        prev = Pm.loc[N[key].values[rows], c].values
        if (X[c].values[rows] != prev).any():
            return False
        if c in ts:
            continue
        if rel is None:
            return False
        na = pd.to_numeric(pd.Series(N[c].values[rows]), errors="coerce").values
        nb = pd.to_numeric(pd.Series(prev), errors="coerce").values
        with np.errstate(all="ignore"):
            if not (np.isfinite(na) & np.isfinite(nb) & (np.abs(na - nb) <= rel * np.abs(nb))).all():
                return False
    return True


def restore_bytes(b):
    X = _read(b)
    for c in ts_columns(X.columns):
        if len(X):
            X[c] = X[c].iloc[-1]
    return _write(X)


def _git(repo, *a, text=False):
    r = subprocess.run(["git", "-C", repo] + list(a), capture_output=True, text=text)
    return r.stdout if r.returncode == 0 else ("" if text else b"")


def main(argv):
    cmd = argv[1]
    if cmd == "restore":
        open(argv[3], "wb").write(restore_bytes(open(argv[2], "rb").read()))
        return
    if cmd != "apply":
        raise SystemExit(f"不明なコマンド: {cmd}")
    repo = argv[2]; rest = argv[3:]; rel = None; changed = False; files = []
    i = 0
    while i < len(rest):
        if rest[i] == "--rel":
            rel = float(rest[i + 1]); i += 2
        elif rest[i] == "--changed":
            changed = True; i += 1
        else:
            files.append(rest[i]); i += 1
    if changed:
        files += [f for f in _git(repo, "diff", "--name-only", "HEAD", "--", "*.csv", text=True).splitlines() if f]
    tot = {"files": 0, "compacted": 0, "cells_kept": 0, "ts_rows_kept": 0}
    other = {}
    for f in files:
        p = f"{repo}/{f}"
        try:
            new_b = open(p, "rb").read()
        except FileNotFoundError:
            continue
        out, s, st = compact_bytes(_git(repo, "show", f"HEAD:{f}"), new_b, rel)
        tot["files"] += 1
        if s == "compacted":
            tmp = p + ".b04tmp"
            open(tmp, "wb").write(out); os.replace(tmp, p)        # 途中で止まっても元のファイルが壊れないように
            tot["compacted"] += 1
        else:
            other[s] = other.get(s, 0) + 1
        tot["cells_kept"] += st["cells_kept"]; tot["ts_rows_kept"] += st["ts_rows_kept"]
    print(f"B04{'＋B04b（rel ' + str(rel) + '）' if rel is not None else ''}: CSV {tot['files']}・整理 {tot['compacted']}・"
          f"前の値に戻したマス {tot['cells_kept']}・時刻を前のままにした行 {tot['ts_rows_kept']}・その他 {other}")


if __name__ == "__main__":
    main(sys.argv)
