"""Veil × talks. — product UI. Synthetic identities and ephemeral local EVM only.

All state changes go through the same backend calls as before:
DemoCampus.scan (via Door.scan), DemoCampus.revoke, CampusChain.create_event,
CampusChain.create_perk and CampusChain.unlock_perk. The ui/ package only
reads state and renders it.
"""
import time

import altair as alt
import numpy as np
import pandas as pd
import streamlit as st
from veil import templates

from gateway import to_id
from gateway.demo_campus import DemoCampus
from ui import catalog
from ui import components as ui
from ui import insights
from ui.theme import apply_theme

st.set_page_config(page_title="Veil × talks.", page_icon="🎓", layout="wide", initial_sidebar_state="expanded")
apply_theme()

# ------------------------------------------------------------------ state
if "campus" not in st.session_state:
    try:
        campus = DemoCampus()
        for _name, _price, _supply in catalog.EXTRA_PERKS:
            campus.chain.create_perk(_name, _price, _supply)
            campus.perks.append(_name)
    except Exception as exc:
        st.error(f"Demo setup failed ({type(exc).__name__}). Compile contracts and reload.")
        st.stop()
    st.session_state.campus = campus
    st.session_state.history = []
c = st.session_state.campus
chain = c.chain
st.session_state.setdefault("page", "home")
st.session_state.setdefault("sid", next(iter(c.raw)))
st.session_state.setdefault("event_meta", {})
st.session_state.setdefault("perk_meta", {})

PAGES = {
    "home": ":material/home: Home",
    "pass": ":material/badge: My pass",
    "events": ":material/event: Events",
    "rewards": ":material/redeem: Rewards",
    "scan": ":material/face: Veil check-in",
    "admin": ":material/admin_panel_settings: Admin",
    "ledger": ":material/account_tree: Blockchain evidence",
}


def go(page, **values):
    st.session_state.page = page
    for k, v in values.items():
        st.session_state[k] = v


def attempt(action, label):
    try:
        receipt = action()
        st.session_state.history.append((label, receipt.transactionHash.hex()))
        st.session_state.feedback = ("success", label)
    except Exception as e:
        st.session_state.feedback = ("error", f"Rejected or unavailable ({type(e).__name__})")


def event_meta(name):
    return catalog.event(name, st.session_state.event_meta.get(name))


def perk_meta(name):
    return catalog.perk(name, st.session_state.perk_meta.get(name))


def wallets():
    return {catalog.student(s)["name"].split()[0]: c.registry.wallet_of(s) for s in c.raw} | {
        "Admin (IE)": c.admin, "Door scanner": c.gate}


def show_feedback():
    if "feedback" in st.session_state:
        kind, message = st.session_state.pop("feedback")
        if kind == "success":
            st.toast(message, icon="✅")
            st.success(message, icon=":material/check_circle:")
        else:
            st.error(message, icon=":material/error:")


def demo_banner():
    ui.banner("Classroom simulation · synthetic identities, local test blockchain. "
              "No real faces, funds, campus integration or production security.")


# ------------------------------------------------------------------ sidebar
with st.sidebar:
    ui.render(ui.brand())
    st.divider()
    sid = st.selectbox("Viewing as", list(c.raw), key="sid",
                       format_func=lambda s: catalog.student(s)["name"])
    me = catalog.student(sid)
    ui.render(ui.persona(me["name"], me["programme"], me["color"]))
    st.write("")
    st.radio("Navigate", list(PAGES), key="page", format_func=PAGES.get, label_visibility="collapsed")
    st.divider()
    with st.expander("🎬  Live demo script"):
        st.markdown(
            "1. **Veil check-in** → Sara at *SG debate*.\n"
            "2. Scan again → no double reward.\n"
            "3. Scan Sara at *Climate talk*.\n"
            "4. **Rewards** → redeem the priority ticket.\n"
            "5. **Blockchain evidence** → minted vs burned.\n"
            "6. **Admin** → revoke Sara, scan again.")
    if st.button("Reset demo", icon=":material/restart_alt:", width="stretch"):
        del st.session_state.campus
        del st.session_state.history
        for key in ("feedback", "last_trace", "event_meta", "perk_meta", "sid", "scan_sid", "scan_event", "ev_filter"):
            st.session_state.pop(key, None)
        st.rerun()
    st.caption("Local simulation · synthetic data only")

wallet = c.registry.wallet_of(sid)
page = st.session_state.page


# ------------------------------------------------------------------ pages
def page_home():
    minted = chain.token.functions.lifetimeMinted().call()
    attendance = sum(insights.event_info(chain, ev)["count"] for ev in c.events)
    redeemed = sum(insights.perk_info(chain, p)["claimed"] for p in c.perks)
    ui.render(f"""
<div class="v-hero">
  <div class="v-hero-orb"></div>
  <div class="v-hero-face">{ui.face(112)}</div>
  {ui.pill('Campus rewards · synthetic identity demo', 'brand')}
  <h1>Show up to campus events.<br><span class="grad">Get rewarded for it.</span></h1>
  <p>Veil × talks. turns attending talks, debates and hackathons into <b>TALK</b> — campus reward units you can spend on illustrative perks.
  An authorised scanner reports check-ins; contracts prevent duplicate rewards for the same registered student and event.</p>
  <div class="v-hero-stats">
    <div><b>{len(c.events)}</b><span>demo events</span></div>
    <div><b>{attendance}</b><span>accepted check-ins</span></div>
    <div><b>{minted}</b><span>TALK earned so far</span></div>
    <div><b>{redeemed}</b><span>perks redeemed</span></div>
  </div>
</div>""")
    st.write("")
    b1, b2, b3, _ = st.columns([1.2, 1.2, 1.2, 3])
    b1.button("Browse events", type="primary", icon=":material/event:", on_click=go, args=("events",), width="stretch")
    b2.button("Try a check-in", icon=":material/face:", on_click=go, args=("scan",), width="stretch")
    b3.button("See rewards", icon=":material/redeem:", on_click=go, args=("rewards",), width="stretch")

    ui.section("How it works", "Three steps. No crypto knowledge needed.")
    ui.render("""
<div class="v-steps">
  <div class="v-step"><div class="n" style="background:var(--brand-soft);color:var(--brand)">1</div><h4>Show up</h4>
    <p>Pick a talk, debate or hackathon. Walk up to the door like you normally would.</p></div>
  <div class="v-step"><div class="n" style="background:var(--mint-soft);color:var(--mint)">2</div><h4>Get verified by Veil</h4>
    <p>A synthetic face-vector match checks a credential. The demo retains synthetic embeddings and does not use a camera.</p></div>
  <div class="v-step"><div class="n" style="background:var(--amber-soft);color:#A15C00">3</div><h4>Earn & spend TALK</h4>
    <p>Each eligible check-in credits TALK to your student wallet. Spend it on priority tickets, coffee, study rooms and merch.</p></div>
</div>""")

    ui.section("Why a blockchain?", "What it actually does for students — in plain language.")
    a, b, d = st.columns(3)
    for col, (icon, title, text) in zip((a, b, d), [
        ("🛡️", "No duplicate rewards", "The contract checks the authorised gate, valid pass and event rules. Gates are trusted oracles; physical attendance is not proven."),
        ("🔍", "Rules anyone can check", "Every TALK created or spent is recorded on a shared ledger. Issuance and burns are auditable; privileged roles can change future rules within contract limits."),
        ("🔁", "Your pass, your control", "The issuer can revoke a pass and replace its wallet. Readers need current state; real lost-device recovery is not implemented."),
    ]):
        col.html(f'<div class="v-step"><div class="n" style="background:#F0F1F7;font-size:1.2rem">{icon}</div>'
                 f'<h4>{title}</h4><p>{text}</p></div>')
    st.write("")


def page_pass():
    show_feedback()
    valid = chain.is_valid(wallet)
    balance = chain.balance(wallet)
    rep = chain.reputation(wallet)
    owned = [p for p in c.perks if chain.has_perk(p, wallet)]
    ui.page_header("Student dashboard", f"Hi {me['name'].split()[0]} 👋",
                   "Your Student Pass, TALK balance and everything you've done on campus.")
    st.write("")
    left, right = st.columns([1.05, 1], gap="large")
    with left:
        ui.render(ui.pass_card(me, valid, insights.pass_id(chain, wallet), wallet, insights.veil_did(c, sid)))
        st.write("")
        tier, nxt = catalog.tier(rep)
        if nxt:
            frac = (rep - tier[0]) / (nxt[0] - tier[0])
            nxt_txt = f"{nxt[0] - rep} more event{'s' if nxt[0] - rep != 1 else ''} to reach <b>{nxt[1]} {nxt[2]}</b>"
        else:
            frac, nxt_txt = 1.0, "Top tier reached — thank you for showing up!"
        with st.container(key="panel_tier"):
            ui.render(f'<div class="v-tier"><div class="badge" style="background:{tier[3]}">{tier[2]}</div>'
                      f'<div style="flex:1"><div class="v-eyebrow" style="margin:0 0 4px">Reputation tier</div>'
                      f'<div style="font:800 1.3rem var(--display)">{tier[1]}</div>{ui.bar(frac)}'
                      f'<div class="v-mini"><span>{nxt_txt}</span><span>{rep} pts</span></div></div></div>')
    with right:
        s1, s2 = st.columns(2)
        s1.html(ui.stat("TALK balance", balance, "🪙", "amber", "Spend it in Rewards", "TALK"))
        s2.html(ui.stat("Reputation", rep, "⭐", "brand", "+1 per verified event"))
        s3, s4 = st.columns(2)
        attended = sum(chain.already_checked_in(ev, wallet) for ev in c.events) if valid else rep
        s3.html(ui.stat("Recorded check-ins", f"{attended}/{len(c.events)}", "📅", "mint", "Demo event catalogue"))
        s4.html(ui.stat("Perks owned", len(owned), "🎁", "rose", ", ".join(owned) if owned else "None yet"))
        st.write("")
        if not valid:
            st.error("This Student Pass has been revoked. Check-ins and redemptions are blocked until IE re-issues it.",
                     icon=":material/block:")
        else:
            nxt_perk = min((p for p in c.perks if p not in owned and insights.perk_info(chain, p)["remaining"] > 0),
                           key=lambda p: insights.perk_info(chain, p)["price"], default=None)
            if nxt_perk:
                price = insights.perk_info(chain, nxt_perk)["price"]
                with st.container(key="panel_goal"):
                    ui.render(f'<div class="v-eyebrow" style="margin-bottom:6px">Next reward</div>'
                              f'<div style="display:flex;justify-content:space-between;align-items:center">'
                              f'<b style="font:700 1.02rem var(--display)">{ui.e(perk_meta(nxt_perk)["emoji"])} {ui.e(nxt_perk)}</b>'
                              f'{ui.pill(f"{price} TALK", "amber")}</div>{ui.bar(balance / price, "amber")}'
                              f'<div class="v-mini"><span>{"Ready to redeem!" if balance >= price else f"{price - balance} TALK to go"}</span>'
                              f'<span>{min(balance, price)}/{price}</span></div>')
                    st.button("Go to rewards", icon=":material/arrow_forward:", on_click=go, args=("rewards",))

    ui.section("Recent activity", "Read straight from the smart contracts' event logs.")
    rows = insights.student_activity(chain, wallet, c.events, c.perks)
    for r in rows:
        r["title"] = event_meta(r["name"])["title"] if r["kind"] == "earn" else r["name"]
    with st.container(key="panel_feed"):
        ui.render(ui.feed(rows))


def page_events():
    ui.page_header("Discover", "Explore demo events",
                   "Check in with Veil at the door and TALK is credited to your wallet after a successful check-in.")
    st.write("")
    cats = sorted({event_meta(ev)["category"] for ev in c.events})
    choice = st.segmented_control("Filter", ["All", *cats], default="All", key="ev_filter", label_visibility="collapsed")
    shown = [ev for ev in c.events if choice in (None, "All") or event_meta(ev)["category"] == choice]
    valid = chain.is_valid(wallet)
    cols = st.columns(3, gap="medium")
    for i, ev in enumerate(shown):
        meta, info = event_meta(ev), insights.event_info(chain, ev)
        attended = valid and chain.already_checked_in(ev, wallet)
        open_ = info["open"] and info["gate_authorized"]
        status = (ui.pill("You attended", "mint", True) if attended else
                  ui.pill("Open", "brand", True) if open_ else ui.pill("Closed", "ghost"))
        with cols[i % 3]:
            with st.container(key=f"card_ev_{i}"):
                ui.render(f"""
<div class="v-ecard-top" style="background:{meta['gradient']}"><span class="cat">{ui.e(meta['category'])}</span><span class="emoji">{ui.e(meta['emoji'])}</span></div>
<div class="v-ecard-body">
  <h4>{ui.e(meta['title'])}</h4>
  <div class="when">🕒 {ui.e(meta['when'])} · 📍 {ui.e(meta['where'])} · {ui.e(meta['host'])}</div>
  <p class="desc">{ui.e(meta['blurb'])}</p>
  <div class="v-ecard-foot"><div class="v-reward">+{info['reward']} <small>TALK reward</small></div>{status}</div>
  {ui.bar(info['count'] / max(info['capacity'], 1), 'mint')}
  <div class="v-mini"><span>{info['count']} checked in</span><span>{info['capacity'] - info['count']} spots left</span></div>
</div>""")
                st.button("Attended ✓" if attended else "Check in at the door", key=f"ev_go_{i}",
                          type="secondary" if attended else "primary", disabled=bool(attended or not open_ or not valid),
                          icon=None if attended else ":material/face:", width="stretch",
                          on_click=go, args=("scan",), kwargs={"scan_event": ev, "scan_sid": sid})
    if not shown:
        st.info("No events in this category yet.")


def page_rewards():
    balance = chain.balance(wallet)
    valid = chain.is_valid(wallet)
    h1, h2 = st.columns([3, 1.1], vertical_alignment="bottom")
    with h1:
        ui.page_header("Rewards marketplace", "Spend your TALK",
                       "Redeeming a perk burns the TALK you spend — it's removed from circulation for good.")
    h2.html(ui.stat("Your balance", balance, "🪙", "amber", me["name"], "TALK"))
    show_feedback()
    if not valid:
        st.error("Your Student Pass is revoked, so redemptions are disabled.", icon=":material/block:")
    st.write("")
    cols = st.columns(3, gap="medium")
    for i, perk in enumerate(c.perks):
        data = chain.perks.functions.perks(to_id(perk)).call()
        meta = perk_meta(perk)
        owned = chain.has_perk(perk, wallet)
        affordable = chain.balance(wallet) >= data[0]
        remaining = chain.perk_remaining(perk)
        if owned:
            state = ui.pill("Claimed", "mint", True)
        elif not data[3]:
            state = ui.pill("Closed", "ghost")
        elif remaining == 0:
            state = ui.pill("Sold out", "rose")
        elif affordable:
            state = ui.pill("Ready to redeem", "brand", True)
        else:
            state = ui.pill(f"Earn {data[0] - balance} more", "amber")
        with cols[i % len(cols)]:
            with st.container(key=f"card_perk_{i}"):
                ui.render(f"""
<div class="v-perk-top"><div class="v-perk-ico" style="background:{meta['tint']}">{ui.e(meta['emoji'])}</div>
  <div class="v-price"><b>{data[0]}</b><span>TALK</span></div></div>
<div class="v-ecard-body">
  <div style="margin-bottom:6px">{ui.pill(meta['category'], 'ghost')}</div>
  <h4>{ui.e(perk)}</h4><p class="desc">{ui.e(meta['blurb'])}</p>
  {ui.bar(remaining / max(data[1], 1), 'amber')}
  <div class="v-mini"><span>{remaining} of {data[1]} left</span><span>{state}</span></div>
</div>""")
                if st.button("Claimed" if owned else f"Redeem · {data[0]} TALK", key="redeem_" + perk,
                             type="secondary" if owned else "primary", width="stretch",
                             icon=":material/check:" if owned else ":material/redeem:",
                             disabled=owned or not chain.is_valid(wallet) or not data[3] or not affordable or remaining == 0):
                    attempt(lambda: chain.unlock_perk(perk, wallet), f"Perk redeemed: {perk}")
                    st.rerun()


def _scan_steps(trace, event, upto=None):
    r = trace.result
    reason = r.reason
    n_blocks = len(c.matcher.veil.ledger.blocks)
    best = trace.best
    who = catalog.student(best.student_id)["name"] if best else None
    steps = [
        ("ok", "📷", "Capture", "A new synthetic 128-number embedding is generated; no camera is used."),
        ("ok", "🔐", "Protect", "Numbers scrambled with the student's secret salt into a 64-number <b>cancellable</b> template. "
                               "The projection reduces dimension; cryptographic irreversibility is not established."),
        ("ok" if trace.integrity else "fail", "⛓️", "Check the Veil credential ledger",
         f"{n_blocks} blocks · hash links and simulated 2-of-3 HMAC approvals verified."
         if trace.integrity else "Ledger integrity check failed — access denied."),
    ]
    if best and best.granted:
        steps.append(("ok", "🧬", "Match", f"Closest enrolled key: <b>{who}</b> · distance {best.distance:.3f} "
                                          f"(must be ≤ {templates.MATCH_THRESHOLD})."))
    else:
        revoked = [x for x in trace.candidates if not np.isfinite(x.distance)]
        extra = f" {len(revoked)} credential(s) unavailable." if revoked else ""
        close = f" Closest: distance {best.distance:.2f}." if best else ""
        steps.append(("fail", "🧬", "Match", f"No enrolled face key within the threshold.{close}{extra}"))
    if reason in ("face not recognised", "authentication unavailable"):
        steps += [("skip", "🪪", "Student Pass", "Not checked — no identity."), ("skip", "🪙", "Check-in & reward", "Nothing written.")]
    elif reason in ("no wallet registered", "pass missing or revoked"):
        steps += [("fail", "🪪", "Student Pass", "StudentPass contract says this pass is <b>missing or revoked</b>."),
                  ("skip", "🪙", "Check-in & reward", "Blocked — no TALK issued.")]
    else:
        steps.append(("ok" if trace.pass_valid else "fail", "🪪", "Student Pass",
                      f"StudentPass contract: pass #{insights.pass_id(chain, r.wallet):04d} was valid at scan time."
                      if trace.pass_valid and r.wallet else "Eligibility could not be established."))
        if event is None and r.granted:
            steps.append(("ok", "🚪", "Door", "Door-only access granted. No EVM transaction; a simulated Veil log is written."))
        elif reason == "checked in":
            steps.append(("ok", "🪙", "Check-in & reward",
                          f"<code>EventCheckIn.checkIn()</code> confirmed · <b>+{r.tokens_earned} TALK</b> minted to the pass."))
        elif reason.startswith("already"):
            steps.append(("ok", "🪙", "Check-in & reward", "Already checked in to this event — the contract refuses a second reward."))
        else:
            steps.append(("fail", "🪙", "Check-in & reward", ui.e(reason)))
    if upto is not None:
        steps = [s if i < upto else (("run" if i == upto else "wait"),) + s[1:] for i, s in enumerate(steps)]
    return steps


def page_scan():
    ui.page_header("Veil authentication · synthetic", "Door check-in",
                   "Simulate the scanner at an event entrance and watch every step happen — from face to blockchain.")
    st.write("")
    left, right = st.columns([1, 1.25], gap="large")
    options = [*c.raw, "unknown"]
    st.session_state.setdefault("scan_sid", sid)
    st.session_state.setdefault("scan_event", c.events[0])
    if st.session_state.scan_event not in ["Door only", *c.events]:
        st.session_state.scan_event = c.events[0]
    with left:
        with st.container(key="panel_scanner"):
            ui.render(ui.scanner())
            st.write("")
            student = st.selectbox("Who is at the door?", options, key="scan_sid",
                                   format_func=lambda s: "Unknown visitor (not enrolled)" if s == "unknown"
                                   else catalog.student(s)["name"])
            event = st.selectbox("Event", ["Door only", *c.events], key="scan_event",
                                 format_func=lambda ev: "🚪 Door only (no reward)" if ev == "Door only"
                                 else f"{event_meta(ev)['emoji']} {event_meta(ev)['title']}")
            go_scan = st.button("Authenticate and check in", type="primary", icon=":material/face:", width="stretch")
        st.caption("Synthetic biometric vectors only — no camera, no real faces.")

    with right:
        if go_scan:
            ev = None if event == "Door only" else event
            trace = insights.traced_scan(c, student, ev)
            result = trace.result
            if result.tx_hash:
                st.session_state.history.append(("Check-in", result.tx_hash))
            st.session_state.last_trace = (trace, ev, student)
            holder = st.empty()
            steps = _scan_steps(trace, ev)
            for i in range(len(steps)):
                holder.html(ui.pipeline(_scan_steps(trace, ev, upto=i)))
                time.sleep(0.4)
            holder.empty()
        if "last_trace" in st.session_state and st.session_state.last_trace[1:] != (None if event == "Door only" else event, student):
            st.session_state.pop("last_trace")
        if "last_trace" not in st.session_state:
            ui.render(ui.pipeline([("wait", "📷", "Capture", "Waiting for a scan…"),
                                   ("wait", "🔐", "Protect", "Template is scrambled with a per-student secret."),
                                   ("wait", "⛓️", "Check the Veil credential ledger", "Is the face key still valid?"),
                                   ("wait", "🧬", "Match", "Compare distances, never photos."),
                                   ("wait", "🪪", "Student Pass", "Is the on-chain pass valid?"),
                                   ("wait", "🪙", "Check-in & reward", "Mint TALK — once per event.")]))
            return
        trace, ev, scanned = st.session_state.last_trace
        r = trace.result
        name = catalog.student(r.student_id)["name"] if r.student_id else "Unknown visitor"
        if r.granted and r.tokens_earned:
            card = ui.result_card("ok", "🎉", f"Welcome, {name.split()[0]}!",
                                  f"Checked in to <b>{ui.e(event_meta(ev)['title'])}</b> · <b>+{r.tokens_earned} TALK</b> added to the Student Pass.")
        elif r.granted and ev and "already" in r.reason:
            card = ui.result_card("warn", "🔁", f"Welcome back, {name.split()[0]}",
                                  "Already checked in to this event — no extra TALK. Other forms of reward farming remain possible.")
        elif r.granted:
            card = ui.result_card("ok", "🚪", f"Door open · {name}", "Synthetic credential matched. Door-only access, no reward.")
        else:
            card = ui.result_card("fail", "⛔", "Access denied", f"{ui.e(r.reason.capitalize())}. No reward confirmed by the gateway.")
        st.caption("Result of the last synthetic scan; run a new scan to refresh.")
        ui.render(card)
        st.write("")
        ui.render(ui.pipeline(_scan_steps(trace, ev)))

    st.write("")
    with st.expander("🔬  Behind the scenes — what Veil actually compared", expanded=True):
        a, b = st.columns(2, gap="large")
        with a:
            ui.render('<div class="v-eyebrow">Live face template · 128 numbers</div>' + ui.vector_svg(trace.live, color="#0EA5E9"))
            if trace.protected is not None:
                ui.render('<div class="v-eyebrow" style="margin-top:14px">Protected template · 64 numbers (what is compared)</div>'
                          + ui.vector_svg(trace.protected, color="#7C3AED"))
            st.caption("The matcher compares protected vectors. Revocation invalidates the old credential in the demo; leaked biometric information may remain sensitive.")
        with b:
            if trace.best is not None:
                ui.render(f'<div class="v-eyebrow">Distance to closest enrolled key · {trace.best.distance:.3f}</div>'
                          + ui.gauge(trace.best.distance, templates.MATCH_THRESHOLD))
            df = pd.DataFrame([{
                "Enrolled key": catalog.student(x.student_id)["name"],
                "Distance": None if not np.isfinite(x.distance) else round(x.distance, 3),
                "Result": "Match" if x.granted else x.reason,
            } for x in trace.candidates])
            st.dataframe(df, hide_index=True, width="stretch")
            if trace.new_blocks:
                blk = trace.new_blocks[-1]
                st.caption(f"Veil ledger block #{blk.index} · {blk.kind} · pseudonymous event, no name or DID · "
                           f"{len(blk.approvals)} simulated HMAC approvals")
            if r.tx_hash:
                st.caption("Blockchain transaction")
                st.code(r.tx_hash, language=None)


def page_admin():
    ui.page_header("Administrator", "Campus control room",
                   "Create events, list perks and manage student credentials. Events and perks use EVM transactions; biometric revocation also updates the simulated Veil ledger.")
    st.caption("All roles are simulated by this trusted local process; tabs are not access control.")
    t_events, t_perks, t_creds = st.tabs([":material/event: Events", ":material/sell: Perks", ":material/badge: Credentials"])

    with t_events:
        f, lst = st.columns([1, 1.3], gap="large")
        with f:
            with st.form("event", clear_on_submit=True):
                st.markdown("#### New event")
                name = st.text_input("Unique event name", placeholder="e.g. Founders fireside chat")
                a, b = st.columns(2)
                reward = a.number_input("Reward (TALK)", 1, 1000, 100)
                capacity = b.number_input("Capacity", 1, 1000, 100)
                a, b = st.columns(2)
                category = a.selectbox("Category", ["Community", "Careers", "Civic", "Sustainability", "Tech", "Culture"])
                when = b.text_input("When", placeholder="Thu · 19:00")
                where = st.text_input("Where", placeholder="Auditorium B")
                blurb = st.text_area("Description", placeholder="What will students get out of it?", height=80)
                st.caption("Reward and capacity are enforced on-chain (max 1000). Description fields are display-only.")
                if st.form_submit_button("Create event", type="primary", icon=":material/add:", width="stretch"):
                    if not name.strip() or name.strip() == "Door only": st.error("Enter a unique non-reserved event name")
                    else:
                        try:
                            chain.create_event(name.strip(), int(reward), int(capacity))
                            c.events.append(name.strip())
                            st.session_state.event_meta[name.strip()] = {
                                "category": category, "when": when or "Coming up", "where": where or "On campus", "blurb": blurb}
                            st.success("Event created and demo gate authorized")
                        except Exception as e: st.error(f"Rejected by the contract ({type(e).__name__}) — names must be unique.")
        with lst:
            st.markdown("#### Live events")
            st.dataframe(pd.DataFrame([{
                "Event": f"{event_meta(ev)['emoji']} {event_meta(ev)['title']}",
                "Reward": insights.event_info(chain, ev)["reward"],
                "Check-ins": insights.event_info(chain, ev)["count"],
                "Fill": insights.event_info(chain, ev)["count"] / max(insights.event_info(chain, ev)["capacity"], 1),
                "Status": "Open" if insights.event_info(chain, ev)["open"] and insights.event_info(chain, ev)["gate_authorized"] else "Closed / expired / full / unassigned gate",
            } for ev in c.events]), hide_index=True, width="stretch", column_config={
                "Reward": st.column_config.NumberColumn(format="%d TALK"),
                "Fill": st.column_config.ProgressColumn("Capacity used", min_value=0, max_value=1, format="percent")})

    with t_perks:
        f, lst = st.columns([1, 1.3], gap="large")
        with f:
            with st.form("perk", clear_on_submit=True):
                st.markdown("#### New perk")
                name = st.text_input("Unique perk name", placeholder="e.g. Gym day pass")
                a, b = st.columns(2)
                price = a.number_input("Price in TALK", 1, 1000000, 200)
                supply = b.number_input("Inventory", 1, 1000, 50)
                a, b = st.columns([1, 3])
                emoji = a.text_input("Icon", "🎁", max_chars=2)
                blurb = b.text_input("Short description", placeholder="What does the student get?")
                if st.form_submit_button("Create perk", type="primary", icon=":material/add:", width="stretch"):
                    if not name.strip(): st.error("Name required")
                    else:
                        try:
                            chain.create_perk(name.strip(), int(price), int(supply))
                            c.perks.append(name.strip())
                            st.session_state.perk_meta[name.strip()] = {"emoji": emoji or "🎁", "blurb": blurb}
                            st.success("Perk created")
                        except Exception as e: st.error(f"Rejected by the contract ({type(e).__name__}) — names must be unique.")
        with lst:
            st.markdown("#### Inventory")
            rows = []
            for p in c.perks:
                info = insights.perk_info(chain, p)
                rows.append({"Perk": f"{perk_meta(p)['emoji']} {p}", "Price": info["price"], "Redeemed": info["claimed"],
                             "Left": info["remaining"], "Stock": info["remaining"] / max(info["supply"], 1),
                             "TALK burned": info["claimed"] * info["price"]})
            st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch", column_config={
                "Price": st.column_config.NumberColumn(format="%d TALK"),
                "Stock": st.column_config.ProgressColumn("Stock left", min_value=0, max_value=1, format="percent")})

    with t_creds:
        st.markdown("#### Student credentials")
        st.caption("Revoking cancels both the Veil face key and the on-chain Student Pass. Use it for a lost phone or a student who left.")
        for s in c.raw:
            info, w = catalog.student(s), c.registry.wallet_of(s)
            valid, face = chain.is_valid(w), insights.veil_active(c, s)
            with st.container(key=f"panel_cred_{s}"):
                a, b, d, e_ = st.columns([2.2, 1.2, 1.2, 1], vertical_alignment="center")
                a.html(f'<div style="display:flex;gap:12px;align-items:center">{ui.avatar(info["name"], info["color"], 42)}'
                       f'<div><b>{ui.e(info["name"])}</b><div class="v-mono">{ui.e(info["student_no"])} · {w[:8]}…{w[-4:]}</div></div></div>')
                b.html(f'<div class="v-mini" style="margin-bottom:4px">Student Pass</div>'
                       + (ui.pill("Valid", "mint", True) if valid else ui.pill("Revoked", "rose", True)))
                d.html(f'<div class="v-mini" style="margin-bottom:4px">Veil face key</div>'
                       + (ui.pill("Active", "mint", True) if face else ui.pill("Revoked", "rose", True)))
                with e_:
                    if valid or face:
                        with st.popover("Revoke", icon=":material/block:", width="stretch"):
                            st.markdown(f"**Revoke {info['name']}?**\n\nTheir pass is invalidated on the local chain and "
                                        "they can no longer earn or spend TALK in this demo once revocation is applied.")
                            if st.button("Revoke credential and pass", key=f"revoke_{s}", type="primary"):
                                try:
                                    c.revoke(s)
                                    st.session_state.pop("last_trace", None)
                                    st.session_state.feedback = ("success", f"{info['name']} revoked in both demo stores")
                                except Exception as e:
                                    st.session_state.feedback = ("error", f"Revocation incomplete; reconcile state ({type(e).__name__})")
                                st.rerun()
                    else:
                        st.html(ui.pill("No action", "ghost"))
        show_feedback()


def page_ledger():
    ui.page_header("Blockchain evidence", "Every TALK, accounted for",
                   "Balances, supply and receipt data are read from the local EVM. Names and descriptions are illustrative metadata.")
    st.write("")
    minted = chain.token.functions.lifetimeMinted().call()
    outstanding = chain.total_supply()
    burned = minted - outstanding
    rows = insights.transactions(chain, wallets())
    a, b, d, f = st.columns(4)
    a.html(ui.stat("Lifetime minted", minted, "🌱", "mint", "Created at accepted check-ins", "TALK"))
    b.html(ui.stat("Burned", burned, "🔥", "rose", "Destroyed when perks are redeemed", "TALK"))
    d.html(ui.stat("Outstanding", outstanding, "🪙", "amber", "All issued units not yet burned", "TALK"))
    f.html(ui.stat("Transactions", len(rows), "⛓️", "brand", f"Latest block #{chain.w3.eth.block_number}"))

    ui.section("Where the TALK went", "Minted = burned + outstanding. Read from this local chain; not public explorer evidence.")
    if minted:
        out_pct, burn_pct = outstanding / minted * 100, burned / minted * 100
        ui.render(f'<div class="v-flow"><div style="width:{out_pct:.2f}%;background:linear-gradient(90deg,#F59E0B,#F97316)">'
                  f'{"Outstanding " + str(outstanding) if out_pct > 12 else ""}</div>'
                  f'<div style="width:{burn_pct:.2f}%;background:linear-gradient(90deg,#F43F5E,#BE123C)">'
                  f'{"Burned " + str(burned) if burn_pct > 12 else ""}</div></div>')
        tl = pd.DataFrame(insights.supply_timeline(chain)).melt(["step", "block"], var_name="Series", value_name="TALK")
        chart = alt.Chart(tl).mark_line(interpolate="step-after", strokeWidth=2.5, point=True).encode(
            x=alt.X("step:Q", title="TALK movements, in order", axis=alt.Axis(tickMinStep=1, format="d")), y=alt.Y("TALK:Q", title="TALK"),
            color=alt.Color("Series:N", scale=alt.Scale(domain=["Minted", "Burned", "Outstanding"],
                                                        range=["#0EA371", "#DC2650", "#E08A00"]),
                            legend=alt.Legend(orient="top", title=None)),
            tooltip=["step", "block", "Series", "TALK"]).properties(height=260)
        st.altair_chart(chart, width="stretch")
    else:
        ui.render('<div class="v-empty"><div>🌱</div>No TALK minted yet — run a check-in to see the supply move.</div>')

    ui.section("Transaction explorer", "Successful deployment and application receipts observed by this local process, decoded where possible.")
    st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch", height=360,
                 column_order=["block", "icon", "action", "contract", "function", "from", "status", "gas", "tx"],
                 column_config={"block": st.column_config.NumberColumn("Block", format="#%d"),
                                "icon": st.column_config.TextColumn("", width="small"),
                                "action": "What happened", "contract": "Contract", "function": "Function",
                                "from": "Signed by", "status": "Status",
                                "gas": st.column_config.NumberColumn("Gas", format="%d"), "tx": "Transaction hash"})

    ui.section("Smart contracts", "Four contracts, each with one job. Addresses are local and ephemeral.")
    desc = {"StudentPass": ("🪪", "Non-transferable Student Pass. Issued and revoked by IE."),
            "CampusToken": ("🪙", "TALK reward units. Check-in and perk contracts initially hold mint and burn roles; admin can change roles."),
            "EventCheckIn": ("📅", "Events, authorised door scanners, one reward per student per event."),
            "Perks": ("🎁", "Marketplace inventory and redemptions.")}
    cols = st.columns(4)
    for col, (name, addr) in zip(cols, chain.addresses().items()):
        icon, text = desc[name]
        col.html(f'<div class="v-contract"><span style="font-size:1.4rem">{icon}</span><h5>{name}</h5><p>{text}</p>'
                 f'<span class="v-mono">{addr[:10]}…{addr[-6:]}</span></div>')
    with st.expander("Full contract addresses (JSON)"):
        st.json(chain.addresses())

    l, r = st.columns(2, gap="large")
    with l:
        ok = c.matcher.veil.ledger.verify_chain()
        ui.section("Veil credential ledger", "Simulated ledger with 2-of-3 HMAC approvals; pseudonymous commitments and access metadata.",
                   ui.pill("Integrity verified" if ok else "Integrity FAILED", "mint" if ok else "rose", True))
        tone = {"GENESIS": "ghost", "ENROL": "brand", "ACCESS": "mint", "DENY": "rose", "REVOKE": "amber"}
        blocks = c.matcher.veil.ledger.blocks[-8:][::-1]
        ui.render("".join(
            f'<div class="v-block"><span class="idx">#{blk.index}</span>{ui.pill(blk.kind, tone.get(blk.kind, "ghost"))}'
            f'<span class="v-mono" style="flex:1">{blk.hash[:18]}…</span><span class="v-mono">{len(blk.approvals)}/3 ✓</span></div>'
            for blk in blocks))
    with r:
        ui.section("This session", "Transactions triggered from the app (local evidence, not public explorer links).")
        hist = list(reversed(st.session_state.history))
        if hist:
            ui.render("".join(f'<div class="v-block"><span class="idx">{"✅" if "Check" in lbl else "🎁"}</span>'
                              f'<b style="font-size:.88rem;flex:1">{ui.e(lbl)}</b><span class="v-mono">{tx[:14]}…</span></div>'
                              for lbl, tx in hist))
        else:
            ui.render('<div class="v-empty"><div>🧾</div>Nothing yet — check in or redeem a perk.</div>')
        st.write("Veil simulated ledger integrity:", c.matcher.veil.ledger.verify_chain())


demo_banner()
{"home": page_home, "pass": page_pass, "events": page_events, "rewards": page_rewards,
 "scan": page_scan, "admin": page_admin, "ledger": page_ledger}[page]()
