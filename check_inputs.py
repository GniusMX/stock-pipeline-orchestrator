# check_inputs.py（第269回 B03）: ② がこの実行で読んだ①のファイルが、この実行の①で書かれたかを確かめる
#   使い方: python check_inputs.py <①のフォルダ> <②が読んだファイルの一覧> <①を走らせる直前に作った目印のファイル>
#   出力（標準出力の最後の行）: ok / missing:<ファイル,...>
#   ①を日次（SDA_MODE=daily）で走らせたとき、② の入力が日次の取得から漏れていないかを、実行のたびに確かめるための仕組み。
#   漏れがあれば ④ は ① を all で取り直し、② をやり直す（判定は止めない）。新しいルールで②の入力が増えても、ここで自動で見つかる。
import os, sys
repo1, used_list, marker = sys.argv[1:4]
t0 = os.path.getmtime(marker)
used = []
if os.path.exists(used_list):
    for ln in open(used_list, encoding="utf-8"):
        p = ln.strip()
        if p and p not in used:
            used.append(p)
missing = []
for p in used:
    f = os.path.join(repo1, p)
    if not os.path.exists(f) or os.path.getmtime(f) < t0:
        missing.append(p)
print(f"② の入力 {len(used)}ファイルのうち、この実行の①で書かれていないもの {len(missing)}: {missing[:10]}")
print("ok" if not missing else "missing:" + ",".join(missing))
