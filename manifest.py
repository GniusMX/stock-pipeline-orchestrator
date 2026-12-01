# manifest.py（第269回 B06）: 実行の記録（どの世代の入力から、どの判定を作ったか）を JSON で書く
#   使い方: python manifest.py <出力の JSON> key=value ...（値に @<ファイル> を書くと、そのファイルの SHA-256 を記録）
#   既定で入れるもの: 実行の ID・試行・ワークフロー・時刻（UTC）・Python とパッケージの版
#   ③の判定と同じコミットで保存するので、判定と記録がずれることはない（どの①・②のコミットから作ったかが残る）
import hashlib, json, os, platform, sys, datetime as dt
out = sys.argv[1]
rec = {"schema": 1, "run_id": os.environ.get("GITHUB_RUN_ID", ""), "run_attempt": os.environ.get("GITHUB_RUN_ATTEMPT", ""),
       "workflow": os.environ.get("GITHUB_WORKFLOW", ""), "event": os.environ.get("GITHUB_EVENT_NAME", ""),
       "written_at_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "python": platform.python_version()}
vers = {}
for m in ("numpy", "pandas", "scipy", "sklearn", "yfinance"):
    try:
        vers[m] = __import__(m).__version__
    except Exception:
        vers[m] = None
rec["versions"] = vers
for kv in sys.argv[2:]:
    k, v = kv.split("=", 1)
    if v.startswith("@"):
        p = v[1:]
        if os.path.exists(p):
            h = hashlib.sha256(open(p, "rb").read()).hexdigest()
            rec.setdefault("files_sha256", {})[k] = h
        else:
            rec.setdefault("files_sha256", {})[k] = None
    else:
        rec[k] = v
json.dump(rec, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
print(f"実行の記録: {out}")
