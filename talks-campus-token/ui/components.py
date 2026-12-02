"""Small HTML building blocks rendered with st.html (styles live in theme.py)."""
from __future__ import annotations

import base64
from html import escape

import numpy as np
import streamlit as st


def render(markup: str) -> None:
    st.html(markup)


def e(text) -> str:
    return escape(str(text))


def svg_img(svg: str, style: str = "") -> str:
    """st.html sanitises inline <svg>; embed it as a data-URI image instead."""
    if "xmlns" not in svg:
        svg = svg.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"', 1)
    data = base64.b64encode(svg.encode()).decode()
    return f'<img alt="" src="data:image/svg+xml;base64,{data}" style="{style}">'


FACE_SVG = """<svg width="120" height="140" viewBox="0 0 120 140" fill="none" stroke="#A5B4FC" stroke-width="2">
<ellipse cx="60" cy="66" rx="40" ry="52"/><circle cx="44" cy="58" r="3" fill="#A5B4FC"/><circle cx="76" cy="58" r="3" fill="#A5B4FC"/>
<path d="M60 64 L56 84 L64 84"/><path d="M46 98 Q60 108 74 98"/>
<g stroke="#67E8F9" stroke-width="1" opacity=".6"><line x1="44" y1="58" x2="76" y2="58"/><line x1="44" y1="58" x2="60" y2="84"/>
<line x1="76" y1="58" x2="60" y2="84"/><line x1="60" y1="84" x2="46" y2="98"/><line x1="60" y1="84" x2="74" y2="98"/>
<line x1="46" y1="98" x2="74" y2="98"/></g>
<g fill="#67E8F9"><circle cx="44" cy="58" r="2"/><circle cx="76" cy="58" r="2"/><circle cx="60" cy="84" r="2"/><circle cx="46" cy="98" r="2"/><circle cx="74" cy="98" r="2"/></g></svg>"""


def face(size: int = 120) -> str:
    return svg_img(FACE_SVG, f"width:{size}px;height:{size * 140 / 120:.0f}px")


def pill(text: str, tone: str = "ghost", dot: bool = False) -> str:
    return f'<span class="v-pill {tone}">{"<i class=v-dot></i>" if dot else ""}{e(text)}</span>'


def page_header(eyebrow: str, title: str, subtitle: str = "") -> None:
    render(f'<div class="v-eyebrow">{e(eyebrow)}</div><h1 class="v-h1">{e(title)}</h1>'
           + (f'<p class="v-sub">{e(subtitle)}</p>' if subtitle else ""))


def section(title: str, subtitle: str = "", right: str = "") -> None:
    render(f'<div class="v-section"><div><h3>{e(title)}</h3>'
           + (f"<p>{e(subtitle)}</p>" if subtitle else "") + f"</div><div>{right}</div></div>")


def banner(text: str) -> None:
    render(f'<div class="v-banner">🧪 <span>{e(text)}</span></div>')


def stat(label: str, value, icon: str, tone: str = "brand", sub: str = "", unit: str = "") -> str:
    bg = {"brand": "var(--brand-soft)", "mint": "var(--mint-soft)", "amber": "var(--amber-soft)",
          "rose": "var(--rose-soft)", "sky": "var(--sky-soft)"}[tone]
    return (f'<div class="v-stat"><div class="lbl"><span class="ico" style="background:{bg}">{icon}</span>{e(label)}</div>'
            f'<div class="val">{e(value)}{f"<small>{e(unit)}</small>" if unit else ""}</div>'
            f'<div class="sub">{e(sub)}</div></div>')


def bar(fraction: float, tone: str = "") -> str:
    pct = max(0.0, min(1.0, fraction)) * 100
    return f'<div class="v-bar {tone}"><i style="width:{pct:.1f}%"></i></div>'


def avatar(name: str, color: str, size: int = 38) -> str:
    initials = "".join(p[0] for p in name.split()[:2]).upper()
    return (f'<div class="v-avatar" style="background:{color};width:{size}px;height:{size}px;'
            f'font-size:{size * 0.38:.0f}px">{e(initials)}</div>')


def brand() -> str:
    return ('<div class="v-brand"><div class="v-logo"><span></span></div><div>'
            '<div class="v-brand-name">Veil × talks.</div>'
            '<div class="v-brand-tag">Show up · Get verified · Get rewarded</div></div></div>')


def persona(name: str, sub: str, color: str) -> str:
    return f'<div class="v-persona">{avatar(name, color)}<div><b>{e(name)}</b><small>{e(sub)}</small></div></div>'


def pass_card(student: dict, valid: bool, pass_no: int, wallet: str, did: str | None) -> str:
    status = pill("Active", "mint", dot=True) if valid else pill("Revoked", "rose", dot=True)
    return f"""
<div class="v-pass {'revoked' if not valid else ''}">
  <div class="ring"></div><div class="ring b"></div>
  <div class="top"><div><div class="org">Digital Student Pass</div></div>{status}</div>
  <div class="name">{e(student['name'])}</div>
  <div class="prog">{e(student['programme'])}</div>
  <div class="meta">
    <div><span>Student no.</span><b>{e(student['student_no'])}</b></div>
    <div><span>Pass</span><b>#{pass_no:04d}</b></div>
    <div><span>Wallet</span><b>{e(wallet[:6])}…{e(wallet[-4:])}</b></div>
  </div>
  <div class="meta"><div><span>Veil credential ID</span><b>{e(did or 'not enrolled')}</b></div></div>
  <div class="stamp"><div class="chip"></div></div>
</div>"""


def feed(rows: list[dict]) -> str:
    if not rows:
        return ('<div class="v-empty"><div>🗓️</div>No activity yet. Check in at an event to earn your first TALK.</div>')
    out = []
    for r in rows:
        if r["kind"] == "earn":
            ico, bg, amt, col, verb = "✅", "var(--mint-soft)", f"+{r['amount']} TALK", "var(--mint)", "Checked in"
        elif r["kind"] == "spend":
            ico, bg, amt, col, verb = "🎁", "var(--amber-soft)", f"−{r['amount']} TALK", "#A15C00", "Redeemed"
        else:
            ico, bg, amt, col, verb = "⛔", "var(--rose-soft)", "", "var(--rose)", "Security"
        out.append(f'<div class="v-feed-row"><div class="v-feed-ico" style="background:{bg}">{ico}</div>'
                   f'<div class="v-feed-main"><b>{e(r["title"])}</b><small>{verb} · {e(r["time"])} · '
                   f'<span class="v-mono">block {r["block"]} · {e(r["tx"][:10])}…</span></small></div>'
                   f'<div class="v-feed-amt" style="color:{col}">{amt}</div></div>')
    return '<div class="v-feed">' + "".join(out) + "</div>"


def vector_svg(vec, height: int = 56, color: str = "#4F46E5") -> str:
    v = np.asarray(vec, dtype=float)
    n = len(v)
    m = float(np.max(np.abs(v))) or 1.0
    w = 4
    bars = []
    for i, x in enumerate(v):
        h = abs(x) / m * (height / 2 - 2)
        y = height / 2 - h if x >= 0 else height / 2
        op = 0.35 + 0.65 * abs(x) / m
        bars.append(f'<rect x="{i * w}" y="{y:.1f}" width="{w - 1}" height="{max(h, .8):.1f}" rx="1" fill="{color}" opacity="{op:.2f}"/>')
    svg = (f'<svg viewBox="0 0 {n * w} {height}" width="{n * w}" height="{height}" preserveAspectRatio="none">'
           f'<line x1="0" x2="{n * w}" y1="{height / 2}" y2="{height / 2}" stroke="#E4E7F1"/>{"".join(bars)}</svg>')
    return svg_img(svg, f"width:100%;height:{height}px;display:block")


def gauge(distance: float, threshold: float, maximum: float = 1.5) -> str:
    pos = min(distance, maximum) / maximum * 100
    thr = threshold / maximum * 100
    return (f'<div class="v-gauge"><div class="v-gauge-track" style="background:linear-gradient(90deg,#10B981 0%,#10B981 {thr:.0f}%,#F59E0B {thr:.0f}%,#F43F5E 100%)">'
            f'<div class="v-gauge-thr" style="left:{thr:.1f}%"></div>'
            f'<div class="v-gauge-mark" style="left:calc({pos:.1f}% - 2px)"></div></div>'
            f'<div class="v-gauge-lbl"><span>0 · identical</span><span>match threshold {threshold}</span><span>{maximum} · higher distance</span></div></div>')


def pipeline(steps: list[tuple[str, str, str, str]]) -> str:
    """steps: (state, icon, title, detail) with state in wait|run|ok|fail|skip."""
    out = []
    for state, icon, title, detail in steps:
        mark = {"ok": "✓", "fail": "✕", "skip": "–"}.get(state, icon)
        out.append(f'<div class="v-pstep {state}"><div class="ic">{mark}</div><div><h5>{e(title)}</h5><p>{detail}</p></div></div>')
    return '<div class="v-pipe">' + "".join(out) + "</div>"


def scanner(caption: str = "SYNTHETIC CAPTURE · NO CAMERA USED") -> str:
    return f'<div class="v-scanner"><div class="frame"></div>{face(118)}<div class="line"></div><div class="cap">{e(caption)}</div></div>'


def result_card(tone: str, icon: str, title: str, text: str) -> str:
    return f'<div class="v-result {tone}"><div class="big">{icon}</div><div><h3>{e(title)}</h3><p>{text}</p></div></div>'
