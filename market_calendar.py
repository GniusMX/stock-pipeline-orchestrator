# market_calendar.py（第269回 A03）: 米国株（NYSE）の休場日・短縮取引日の暦。標準ライブラリだけ
#   休場: 元日・キング牧師の日・大統領の日・聖金曜日・戦没者追悼の日・ジューンティーンス（2022〜）・独立記念日・労働者の日・感謝祭・クリスマス
#     土曜は前の金曜、日曜は翌月曜に振り替え（ただし元日が土曜の年は振り替えない: NYSE の規則。例 2022・2028）
#   臨時の休場: 下の SPECIAL_CLOSED（同時多発テロ・元大統領の国葬・ハリケーン）
#   短縮（13:00 終了）: 感謝祭の翌日、12/24（平日で休場でない年）、7/3（平日で、7/4 も平日の年）
#   確認: ① の SPY の実際の取引日（1995〜2026-11）と全日で突き合わせる（tests/t_calendar.py）。NYSE の公表（2026〜2028）とも一致
# 使い方（コマンド）: python market_calendar.py session   → 米東部の今の状態を1行で（open / early_closed / closed_holiday / closed_weekend / pre / post）
import datetime as _dt
import sys

SPECIAL_CLOSED = {
    "2001-09-11", "2001-09-12", "2001-09-13", "2001-09-14",   # 同時多発テロ
    "2004-06-11",                                             # レーガン元大統領の国葬
    "2007-01-02",                                             # フォード元大統領の国葬
    "2012-10-29", "2012-10-30",                               # ハリケーン・サンディ
    "2018-12-05",                                             # ブッシュ（父）元大統領の国葬
    "2025-01-09",                                             # カーター元大統領の国葬
}
EARLY_CLOSE_EXTRA = set()      # 規則の外の短縮取引日（公表があれば足す）
EARLY_CLOSE_SUPPRESS = set()   # 規則では短縮でも、通常の取引になった日（公表があれば足す）


def _easter(y):
    a = y % 19; b = y // 100; c = y % 100; d = b // 4; e = b % 4; f = (b + 8) // 25; g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30; i = c // 4; k = c % 4; l = (32 + 2 * e + 2 * i - h - k) % 7; m = (a + 11 * h + 22 * l) // 451
    month = (h + l - 7 * m + 114) // 31; day = ((h + l - 7 * m + 114) % 31) + 1
    return _dt.date(y, month, day)


def _nth_weekday(y, month, weekday, n):
    d = _dt.date(y, month, 1)
    d += _dt.timedelta(days=(weekday - d.weekday()) % 7)
    return d + _dt.timedelta(weeks=n - 1)


def _last_weekday(y, month, weekday):
    d = _dt.date(y, month + 1, 1) - _dt.timedelta(days=1) if month < 12 else _dt.date(y, 12, 31)
    return d - _dt.timedelta(days=(d.weekday() - weekday) % 7)


def _observed(d, allow_saturday_shift=True):
    if d.weekday() == 5:
        return d - _dt.timedelta(days=1) if allow_saturday_shift else None
    if d.weekday() == 6:
        return d + _dt.timedelta(days=1)
    return d


def holidays(y):
    """その年の休場日（振り替え後）。翌年の元日の振り替え（12/31）は無い（NYSE の規則）"""
    out = set()
    nd = _observed(_dt.date(y, 1, 1), allow_saturday_shift=False)
    if nd is not None:
        out.add(nd)
    out.add(_nth_weekday(y, 1, 0, 3))               # キング牧師の日（1月の第3月曜。1998〜）
    out.add(_nth_weekday(y, 2, 0, 3))               # 大統領の日
    out.add(_easter(y) - _dt.timedelta(days=2))     # 聖金曜日
    out.add(_last_weekday(y, 5, 0))                 # 戦没者追悼の日
    if y >= 2022:
        out.add(_observed(_dt.date(y, 6, 19)))      # ジューンティーンス
    out.add(_observed(_dt.date(y, 7, 4)))           # 独立記念日
    out.add(_nth_weekday(y, 9, 0, 1))               # 労働者の日
    out.add(_nth_weekday(y, 11, 3, 4))              # 感謝祭（第4木曜）
    out.add(_observed(_dt.date(y, 12, 25)))         # クリスマス
    if y < 1998:
        out.discard(_nth_weekday(y, 1, 0, 3))       # キング牧師の日の休場は 1998 年から
    return {d for d in out if d is not None}


def is_holiday(d):
    d = _as_date(d)
    return d in holidays(d.year) or d.isoformat() in SPECIAL_CLOSED


def is_trading_day(d):
    d = _as_date(d)
    return d.weekday() < 5 and not is_holiday(d)


def is_early_close(d):
    """13:00（米東部）で終わる日か"""
    d = _as_date(d)
    if d.isoformat() in EARLY_CLOSE_SUPPRESS or not is_trading_day(d):
        return False
    if d.isoformat() in EARLY_CLOSE_EXTRA:
        return True
    if d == _nth_weekday(d.year, 11, 3, 4) + _dt.timedelta(days=1):
        return True
    if d.month == 12 and d.day == 24:
        return True
    if d.month == 7 and d.day == 3 and _dt.date(d.year, 7, 4).weekday() < 5:
        return True
    return False


def close_minutes(d):
    """その日の引けの時刻（米東部、0時からの分）。休場日は None"""
    if not is_trading_day(d):
        return None
    return 13 * 60 if is_early_close(d) else 16 * 60


def previous_trading_day(d):
    d = _as_date(d) - _dt.timedelta(days=1)
    while not is_trading_day(d):
        d -= _dt.timedelta(days=1)
    return d


def last_closed_session(now_et, settle_minutes=30):
    """米東部の今（naive でも aware でもよい）から見て、『引け済み』の直近の取引日。引けの settle_minutes 分後から当日を数える"""
    d = now_et.date()
    m = now_et.hour * 60 + now_et.minute
    cm = close_minutes(d)
    if cm is not None and m >= cm + settle_minutes:
        return d
    return previous_trading_day(d)


def session_state(now_et):
    d = now_et.date(); m = now_et.hour * 60 + now_et.minute
    if d.weekday() >= 5:
        return "closed_weekend"
    if is_holiday(d):
        return "closed_holiday"
    cm = close_minutes(d)
    if m < 9 * 60 + 30:
        return "pre"
    if m >= cm:
        return "early_closed" if cm == 13 * 60 else "post"
    return "open"


def _as_date(d):
    if isinstance(d, _dt.datetime):
        return d.date()
    if isinstance(d, _dt.date):
        return d
    if hasattr(d, "date") and callable(d.date):
        return d.date()
    return _dt.date.fromisoformat(str(d)[:10])


def _now_et():
    try:
        from zoneinfo import ZoneInfo
        return _dt.datetime.now(ZoneInfo("America/New_York")).replace(tzinfo=None)
    except Exception:
        return _dt.datetime.utcnow() - _dt.timedelta(hours=5)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "session"
    now = _now_et() if len(sys.argv) < 3 else _dt.datetime.fromisoformat(sys.argv[2])
    if cmd == "session":
        print(session_state(now))
    elif cmd == "last_closed":
        print(last_closed_session(now).isoformat())
    else:
        raise SystemExit(f"不明なコマンド: {cmd}")
