"""Global visual identity: palette, typography and Streamlit overrides."""
import streamlit as st

CSS = """
<style>

:root {
  --ink: #0E1330; --ink-2: #2A3052; --muted: #626987; --line: #E4E7F1;
  --bg: #F6F7FB; --card: #FFFFFF;
  --brand: #4F46E5; --brand-2: #7C3AED; --brand-soft: #EEF0FF;
  --mint: #0EA371; --mint-soft: #E3F7EF;
  --amber: #E08A00; --amber-soft: #FFF4DC;
  --rose: #DC2650; --rose-soft: #FDE8EE;
  --sky: #0284C7; --sky-soft: #E0F2FE;
  --radius: 18px;
  --shadow: 0 1px 2px rgba(14,19,48,.04), 0 8px 24px -12px rgba(14,19,48,.12);
  --display: 'Plus Jakarta Sans', 'Inter', system-ui, -apple-system, 'Segoe UI', sans-serif;
  --body: 'Inter', system-ui, -apple-system, 'Segoe UI', sans-serif;
  --mono: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace;
}

html, body, [data-testid="stAppViewContainer"], [data-testid="stMarkdownContainer"], button, input, textarea, select {
  font-family: var(--body);
}
h1, h2, h3, h4 { font-family: var(--display) !important; letter-spacing: -0.02em; color: var(--ink); }
[data-testid="stHeader"] { background: transparent; }
[data-testid="stMainBlockContainer"] { padding-top: 2.2rem; padding-bottom: 4rem; max-width: 1240px; }
[data-testid="stDecoration"] { display: none; }
footer { visibility: hidden; }

/* ---------- sidebar ---------- */
[data-testid="stSidebar"] { background: linear-gradient(180deg, #0E1330 0%, #161B45 100%); border-right: none; }
[data-testid="stSidebar"] * { color: #D9DCF0; }
[data-testid="stSidebar"] [data-testid="stSidebarHeader"] { padding-bottom: 0; }
[data-testid="stSidebar"] hr { border-color: rgba(255,255,255,.08); margin: .8rem 0; }
[data-testid="stSidebar"] [data-testid="stRadio"] [role="radiogroup"] { gap: 2px; display: flex; flex-direction: column; }
[data-testid="stSidebar"] [data-testid="stRadioOption"] {
  padding: 9px 12px; border-radius: 12px; margin: 0; width: 100%; transition: background .15s; cursor: pointer;
}
[data-testid="stSidebar"] [data-testid="stRadioOption"]:hover { background: rgba(255,255,255,.06); }
[data-testid="stSidebar"] [data-testid="stRadioOption"] > div > div:first-child:not([data-testid]) { display: none; }
[data-testid="stSidebar"] [data-testid="stRadioOption"]:has(input:checked) {
  background: linear-gradient(90deg, rgba(124,58,237,.38), rgba(79,70,229,.16));
  box-shadow: inset 2px 0 0 #A5B4FC;
}
[data-testid="stSidebar"] [data-testid="stRadioOption"]:has(input:checked) p { color: #fff; font-weight: 600; }
[data-testid="stSidebar"] [data-testid="stRadioOption"] p { font-size: .95rem; }
[data-testid="stSidebar"] [data-testid="stSelectbox"] [role="group"] { background: rgba(255,255,255,.07); border-color: rgba(255,255,255,.14); }
[data-testid="stSidebar"] [data-testid="stSelectbox"] input { color: #fff !important; -webkit-text-fill-color: #fff; font-weight: 600; }
[data-testid="stSidebar"] [data-baseweb="select"] > div { background: rgba(255,255,255,.06); border-color: rgba(255,255,255,.12); }
[data-testid="stSidebar"] [data-testid="stExpander"] details { background: rgba(255,255,255,.04); border-color: rgba(255,255,255,.08); }
[data-testid="stSidebar"] .stButton button { background: transparent; border: 1px solid rgba(255,255,255,.18); }
[data-testid="stSidebar"] .stButton button:hover { border-color: #A5B4FC; color: #fff; }
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p { font-size: .72rem; text-transform: uppercase; letter-spacing: .08em; color: #8F95BC; }

/* ---------- buttons ---------- */
.stButton button, .stFormSubmitButton button {
  border-radius: 12px; font-weight: 600; font-family: var(--body); padding: .5rem 1rem; transition: all .15s;
}
.stButton button[kind="primary"], .stFormSubmitButton button[kind="primary"],
.stButton button[data-testid="stBaseButton-primary"], .stFormSubmitButton button[data-testid="stBaseButton-primaryFormSubmit"] {
  background: linear-gradient(135deg, var(--brand) 0%, var(--brand-2) 100%); border: none; color: #fff;
  box-shadow: 0 6px 16px -6px rgba(79,70,229,.6);
}
.stButton button[kind="primary"]:hover { filter: brightness(1.08); transform: translateY(-1px); }
.stButton button:disabled { box-shadow: none !important; filter: grayscale(.4); opacity: .55; }

/* ---------- bordered containers become cards ---------- */
[data-testid="stVerticalBlockBorderWrapper"]:has(> div > [data-testid="stVerticalBlock"]) { border-radius: var(--radius); }
div[class*="st-key-card"] {
  background: var(--card); border: 1px solid var(--line) !important; border-radius: var(--radius) !important;
  box-shadow: var(--shadow); padding: 0 !important; overflow: hidden; height: 100%;
}
div[class*="st-key-card"] > div { gap: .55rem; }
div[class*="st-key-card"] .stButton { padding: 0 18px 18px 18px; }
div[class*="st-key-panel"] {
  background: var(--card); border: 1px solid var(--line); border-radius: var(--radius); box-shadow: var(--shadow); padding: 22px 24px;
}
[data-testid="stForm"] { background: var(--card); border: 1px solid var(--line); border-radius: var(--radius); box-shadow: var(--shadow); padding: 22px 24px; }
[data-testid="stTabs"] [data-baseweb="tab-list"] { gap: 6px; border-bottom: 1px solid var(--line); }
[data-testid="stTabs"] [data-baseweb="tab"] { font-weight: 600; padding: 10px 14px; }
[data-testid="stExpander"] details { border-radius: 14px; border-color: var(--line); background: var(--card); }
[data-testid="stAlert"] { border-radius: 14px; }
[data-testid="stDataFrame"] { border-radius: 14px; overflow: hidden; }

/* ---------- custom components ---------- */
.v-eyebrow { font: 600 .72rem/1 var(--body); text-transform: uppercase; letter-spacing: .12em; color: var(--brand); margin-bottom: .55rem; }
.v-h1 { font: 800 2.35rem/1.12 var(--display); letter-spacing: -.03em; color: var(--ink); margin: 0 0 .5rem; }
.v-sub { color: var(--muted); font-size: 1.02rem; line-height: 1.55; max-width: 720px; margin: 0; }
.v-section { margin: 1.6rem 0 .9rem; display: flex; align-items: end; justify-content: space-between; gap: 1rem; }
.v-section h3 { margin: 0; font: 700 1.2rem/1.2 var(--display); }
.v-section p { margin: .25rem 0 0; color: var(--muted); font-size: .92rem; }

.v-brand { display: flex; align-items: center; gap: 10px; padding: 4px 2px 2px; }
.v-logo { width: 38px; height: 38px; border-radius: 11px; display: grid; place-items: center;
  background: conic-gradient(from 210deg, #7C3AED, #4F46E5, #22D3EE, #7C3AED); box-shadow: 0 6px 18px -6px rgba(124,58,237,.8); }
.v-logo span { width: 16px; height: 16px; border-radius: 50%; background: #0E1330; box-shadow: 0 0 0 3px rgba(255,255,255,.85); }
.v-brand-name { font: 800 1.15rem/1 var(--display); color: #fff !important; letter-spacing: -.02em; }
.v-brand-tag { font-size: .72rem; color: #8F95BC !important; margin-top: 3px; }

.v-persona { display: flex; gap: 10px; align-items: center; padding: 10px 12px; border-radius: 14px; background: rgba(255,255,255,.05); border: 1px solid rgba(255,255,255,.08); }
.v-avatar { width: 38px; height: 38px; border-radius: 50%; display: grid; place-items: center; font: 700 .95rem var(--display); color: #fff !important; flex: none; }
.v-persona b { color: #fff !important; font-size: .92rem; }
.v-persona small { display: block; color: #8F95BC !important; font-size: .74rem; }

.v-pill { display: inline-flex; align-items: center; gap: 6px; padding: 4px 10px; border-radius: 999px; font: 600 .74rem/1.2 var(--body); white-space: nowrap; }
.v-pill.brand { background: var(--brand-soft); color: var(--brand); }
.v-pill.mint { background: var(--mint-soft); color: var(--mint); }
.v-pill.amber { background: var(--amber-soft); color: #A15C00; }
.v-pill.rose { background: var(--rose-soft); color: var(--rose); }
.v-pill.sky { background: var(--sky-soft); color: var(--sky); }
.v-pill.ghost { background: #F0F1F7; color: var(--ink-2); }
.v-dot { width: 7px; height: 7px; border-radius: 50%; background: currentColor; }

.v-hero { position: relative; overflow: hidden; border-radius: 26px; padding: 44px 44px 40px; color: #fff;
  background: radial-gradient(1200px 400px at 85% -10%, rgba(34,211,238,.35), transparent 60%),
              radial-gradient(800px 380px at 0% 110%, rgba(124,58,237,.55), transparent 60%),
              linear-gradient(135deg, #0E1330 0%, #1E1B5E 55%, #312E81 100%);
  box-shadow: 0 30px 60px -30px rgba(30,27,94,.7); }
.v-hero h1 { color: #fff !important; font: 800 2.9rem/1.06 var(--display) !important; letter-spacing: -.035em; margin: 14px 0 14px; max-width: 760px; }
.v-hero p { color: #C9CCF2; font-size: 1.1rem; line-height: 1.6; max-width: 640px; margin: 0; }
.v-hero .grad { background: linear-gradient(90deg, #A5B4FC, #67E8F9); -webkit-background-clip: text; background-clip: text; color: transparent; }
.v-hero-orb { position: absolute; right: 48px; top: 50%; transform: translateY(-50%); width: 230px; height: 230px; border-radius: 50%;
  background: conic-gradient(from 0deg, rgba(124,58,237,.0), rgba(103,232,249,.55), rgba(124,58,237,.0) 60%);
  animation: vspin 9s linear infinite; filter: blur(.5px); }
.v-hero-orb::after { content: ""; position: absolute; inset: 18px; border-radius: 50%; background: #1B1A56; box-shadow: inset 0 0 40px rgba(103,232,249,.25); }
.v-hero-face { position: absolute; right: 48px; top: 50%; transform: translateY(-50%); width: 230px; height: 230px; display: grid; place-items: center; z-index: 2; }
@keyframes vspin { to { transform: translateY(-50%) rotate(360deg); } }
.v-hero-stats { display: flex; gap: 34px; margin-top: 30px; flex-wrap: wrap; }
.v-hero-stats div b { display: block; font: 800 1.6rem/1 var(--display); color: #fff; }
.v-hero-stats div span { font-size: .8rem; color: #A9ADD8; }

.v-steps { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.v-step { background: var(--card); border: 1px solid var(--line); border-radius: var(--radius); padding: 22px; box-shadow: var(--shadow); }
.v-step .n { width: 36px; height: 36px; border-radius: 11px; display: grid; place-items: center; font: 800 1rem var(--display); margin-bottom: 14px; }
.v-step h4 { margin: 0 0 6px; font: 700 1.05rem var(--display); }
.v-step p { margin: 0; color: var(--muted); font-size: .9rem; line-height: 1.5; }

.v-stat { background: var(--card); border: 1px solid var(--line); border-radius: var(--radius); padding: 18px 20px; box-shadow: var(--shadow); height: 100%; }
.v-stat .lbl { display: flex; align-items: center; gap: 8px; color: var(--muted); font-size: .8rem; font-weight: 600; }
.v-stat .ico { width: 28px; height: 28px; border-radius: 9px; display: grid; place-items: center; font-size: .95rem; }
.v-stat .val { font: 800 1.9rem/1 var(--display); color: var(--ink); margin: 12px 0 6px; letter-spacing: -.02em; }
.v-stat .val small { font: 600 .9rem var(--body); color: var(--muted); margin-left: 4px; }
.v-stat .sub { font-size: .8rem; color: var(--muted); }

.v-pass { position: relative; border-radius: 22px; padding: 22px 24px; color: #fff; min-height: 218px; overflow: hidden;
  background: radial-gradient(500px 200px at 100% 0%, rgba(103,232,249,.35), transparent 60%), linear-gradient(135deg, #312E81, #4F46E5 50%, #7C3AED);
  box-shadow: 0 24px 40px -24px rgba(79,70,229,.9); }
.v-pass.revoked { background: linear-gradient(135deg, #3B3B4F, #5A5A70); box-shadow: none; }
.v-pass .top { display: flex; justify-content: space-between; align-items: start; }
.v-pass .org { font: 700 .78rem var(--body); letter-spacing: .14em; text-transform: uppercase; opacity: .85; }
.v-pass .name { font: 800 1.55rem/1.1 var(--display); margin-top: 26px; }
.v-pass .prog { opacity: .8; font-size: .86rem; margin-top: 3px; }
.v-pass .meta { display: flex; gap: 24px; margin-top: 18px; font-size: .74rem; }
.v-pass .meta span { display: block; opacity: .65; text-transform: uppercase; letter-spacing: .08em; font-size: .64rem; margin-bottom: 3px; }
.v-pass .meta b { font-family: var(--mono); font-weight: 500; font-size: .78rem; }
.v-pass .chip { width: 42px; height: 32px; border-radius: 7px; background: linear-gradient(135deg, #FDE68A, #F59E0B); opacity: .9; }
.v-pass .stamp { position: absolute; right: 22px; bottom: 20px; }
.v-pass .ring { position: absolute; right: -60px; top: -60px; width: 220px; height: 220px; border-radius: 50%; border: 1px solid rgba(255,255,255,.18); }
.v-pass .ring.b { right: -20px; top: -20px; width: 140px; height: 140px; }

.v-ecard-top { height: 112px; position: relative; padding: 16px 18px; display: flex; flex-direction: column; justify-content: space-between; color: #fff; }
.v-ecard-top .emoji { font-size: 2rem; line-height: 1; }
.v-ecard-top .cat { align-self: flex-start; background: rgba(255,255,255,.2); backdrop-filter: blur(6px); padding: 4px 10px; border-radius: 999px; font: 600 .72rem var(--body); }
.v-ecard-body { padding: 4px 18px 0; }
.v-ecard-body h4 { margin: 0 0 4px; font: 700 1.08rem/1.25 var(--display); }
.v-ecard-body .when { color: var(--muted); font-size: .82rem; margin-bottom: 8px; }
.v-ecard-body p.desc { color: var(--ink-2); font-size: .88rem; line-height: 1.5; margin: 0 0 12px; min-height: 66px; }
.v-ecard-foot { display: flex; justify-content: space-between; align-items: center; gap: 8px; margin-bottom: 4px; }
.v-reward { font: 800 1.05rem var(--display); color: var(--ink); }
.v-reward small { font: 600 .74rem var(--body); color: var(--muted); }
.v-bar { height: 7px; border-radius: 999px; background: #EDEFF6; overflow: hidden; margin: 6px 0 4px; }
.v-bar > i { display: block; height: 100%; border-radius: 999px; background: linear-gradient(90deg, var(--brand), var(--brand-2)); }
.v-bar.mint > i { background: linear-gradient(90deg, #10B981, #22D3EE); }
.v-bar.amber > i { background: linear-gradient(90deg, #F59E0B, #F97316); }
.v-mini { display: flex; justify-content: space-between; font-size: .76rem; color: var(--muted); }

.v-perk-top { padding: 20px 18px 6px; display: flex; justify-content: space-between; align-items: start; }
.v-perk-ico { width: 54px; height: 54px; border-radius: 16px; display: grid; place-items: center; font-size: 1.7rem; }
.v-price { text-align: right; }
.v-price b { font: 800 1.4rem/1 var(--display); color: var(--ink); }
.v-price span { display: block; font-size: .72rem; color: var(--muted); margin-top: 3px; font-weight: 600; }

.v-feed { display: flex; flex-direction: column; }
.v-feed-row { display: flex; align-items: center; gap: 14px; padding: 12px 2px; border-bottom: 1px dashed var(--line); }
.v-feed-row:last-child { border-bottom: none; }
.v-feed-ico { width: 38px; height: 38px; border-radius: 12px; display: grid; place-items: center; font-size: 1.05rem; flex: none; }
.v-feed-main { flex: 1; min-width: 0; }
.v-feed-main b { font-size: .92rem; color: var(--ink); font-weight: 600; }
.v-feed-main small { display: block; color: var(--muted); font-size: .78rem; margin-top: 2px; }
.v-feed-amt { font: 700 .95rem var(--display); white-space: nowrap; }
.v-mono { font-family: var(--mono); font-size: .76rem; color: var(--muted); }
.v-empty { text-align: center; padding: 28px 10px; color: var(--muted); font-size: .9rem; }
.v-empty div { font-size: 1.8rem; margin-bottom: 6px; }

.v-pipe { display: flex; flex-direction: column; gap: 10px; }
.v-pstep { display: flex; gap: 14px; align-items: flex-start; padding: 14px 16px; border-radius: 14px; border: 1px solid var(--line); background: var(--card); transition: all .2s; }
.v-pstep .ic { width: 34px; height: 34px; border-radius: 10px; display: grid; place-items: center; flex: none; font-size: 1rem; background: #F0F1F7; color: var(--muted); }
.v-pstep h5 { margin: 0; font: 700 .95rem var(--display); color: var(--ink); }
.v-pstep p { margin: 3px 0 0; font-size: .82rem; color: var(--muted); line-height: 1.45; }
.v-pstep.wait { opacity: .5; }
.v-pstep.run { border-color: #C7C9FF; background: #F7F7FF; box-shadow: 0 0 0 4px rgba(79,70,229,.08); }
.v-pstep.run .ic { background: var(--brand); color: #fff; animation: vpulse 1s ease-in-out infinite; }
.v-pstep.ok .ic { background: var(--mint-soft); color: var(--mint); }
.v-pstep.fail { border-color: #F7C3D0; background: #FFF8FA; }
.v-pstep.fail .ic { background: var(--rose-soft); color: var(--rose); }
.v-pstep.skip .ic { background: #F0F1F7; color: #A3A8C3; }
.v-pstep.skip { opacity: .6; }
@keyframes vpulse { 50% { transform: scale(.88); } }

.v-result { border-radius: 20px; padding: 22px 24px; display: flex; gap: 18px; align-items: center; }
.v-result.ok { background: linear-gradient(135deg, #E3F7EF, #EAFBF5); border: 1px solid #BDEBD8; }
.v-result.warn { background: linear-gradient(135deg, #FFF4DC, #FFF9EC); border: 1px solid #F8DFA6; }
.v-result.fail { background: linear-gradient(135deg, #FDE8EE, #FFF3F6); border: 1px solid #F7C3D0; }
.v-result .big { width: 56px; height: 56px; border-radius: 18px; display: grid; place-items: center; font-size: 1.7rem; background: #fff; flex: none; }
.v-result h3 { margin: 0; font: 800 1.3rem var(--display) !important; }
.v-result p { margin: 4px 0 0; color: var(--ink-2); font-size: .92rem; }

.v-scanner { position: relative; height: 250px; border-radius: 20px; overflow: hidden; display: grid; place-items: center;
  background: radial-gradient(circle at 50% 40%, #232874 0%, #0E1330 70%); }
.v-scanner .frame { position: absolute; inset: 26px 70px; border: 2px solid rgba(165,180,252,.35); border-radius: 22px; }
.v-scanner .line { position: absolute; left: 70px; right: 70px; height: 2px; background: linear-gradient(90deg, transparent, #67E8F9, transparent);
  box-shadow: 0 0 18px 4px rgba(103,232,249,.55); animation: vscan 2.2s ease-in-out infinite; }
@keyframes vscan { 0%,100% { top: 30px; } 50% { top: 218px; } }
.v-scanner .cap { position: absolute; bottom: 12px; left: 0; right: 0; text-align: center; color: #A9ADD8; font-size: .76rem; letter-spacing: .06em; }

.v-gauge { margin: 10px 0 2px; }
.v-gauge-track { position: relative; height: 12px; border-radius: 999px; background: linear-gradient(90deg, #10B981 0%, #10B981 40%, #F59E0B 40%, #F43F5E 100%); opacity: .85; }
.v-gauge-mark { position: absolute; top: -5px; width: 4px; height: 22px; border-radius: 4px; background: var(--ink); box-shadow: 0 0 0 3px #fff; }
.v-gauge-thr { position: absolute; top: -8px; bottom: -8px; width: 0; border-left: 2px dashed var(--ink-2); }
.v-gauge-lbl { display: flex; justify-content: space-between; font-size: .72rem; color: var(--muted); margin-top: 8px; }

.v-flow { display: flex; align-items: stretch; gap: 0; border-radius: 16px; overflow: hidden; height: 54px; border: 1px solid var(--line); }
.v-flow div { display: flex; align-items: center; justify-content: center; color: #fff; font: 700 .85rem var(--display); min-width: 2px; white-space: nowrap; overflow: hidden; }

.v-contract { background: var(--card); border: 1px solid var(--line); border-radius: 16px; padding: 16px 18px; height: 100%; box-shadow: var(--shadow); }
.v-contract h5 { margin: 8px 0 4px; font: 700 .98rem var(--display); }
.v-contract p { margin: 0 0 10px; font-size: .82rem; color: var(--muted); line-height: 1.45; }

.v-block { display: flex; gap: 12px; align-items: center; padding: 10px 12px; border: 1px solid var(--line); border-radius: 12px; background: var(--card); margin-bottom: 8px; }
.v-block .idx { font: 800 .85rem var(--display); color: var(--muted); width: 34px; }
.v-chainlink { width: 2px; height: 10px; background: var(--line); margin: -8px 0 0 28px; }

.v-banner { display: flex; gap: 10px; align-items: center; padding: 10px 14px; border-radius: 12px; background: #FFF9EC; border: 1px solid #F8DFA6; color: #7A4B00; font-size: .84rem; margin-bottom: 1.2rem; }
.v-tier { display: flex; align-items: center; gap: 14px; }
.v-tier .badge { width: 64px; height: 64px; border-radius: 20px; display: grid; place-items: center; font-size: 1.8rem; flex: none; }

@media (max-width: 1180px) { .v-hero-orb, .v-hero-face { display: none; } }
@media (max-width: 900px) {
  .v-steps { grid-template-columns: 1fr; }
  .v-hero-orb, .v-hero-face { display: none; }
  .v-hero h1 { font-size: 2.1rem !important; }
}
</style>
"""


def apply_theme() -> None:
    st.html(CSS)
