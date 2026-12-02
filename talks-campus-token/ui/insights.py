"""Read-only views over the demo state, used only for display.

Every function here reads contract state, event logs or the Veil ledger. The
single exception is `traced_scan`, which performs exactly the same steps as
`DemoCampus.scan` (same live-capture RNG, same `Door.scan` call) while also
recording what the matcher saw so the UI can explain it.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime

import numpy as np
from veil import templates

from gateway import to_id

ZERO = "0x0000000000000000000000000000000000000000"


# --------------------------------------------------------------- contracts
def event_info(chain, name: str) -> dict:
    reward, active, expires, capacity, count, organizer = chain.checkin.functions.events(to_id(name)).call()
    now = chain.w3.eth.get_block("latest")["timestamp"]
    return {"reward": reward, "active": active, "expires": expires, "capacity": capacity, "count": count,
            "open": bool(active and now < expires and count < capacity),
            "gate_authorized": bool(chain.checkin.functions.authorizedGate(to_id(name), chain.roles.gate).call()
                                    and chain.checkin.functions.hasRole(chain.checkin.functions.GATE_ROLE().call(), chain.roles.gate).call())}


def perk_info(chain, name: str) -> dict:
    price, supply, claimed, active, manager = chain.perks.functions.perks(to_id(name)).call()
    return {"price": price, "supply": supply, "claimed": claimed, "active": active, "remaining": supply - claimed}


def pass_id(chain, wallet: str) -> int:
    return chain.pass_.functions.passOf(wallet).call()


def short(value: str, head: int = 6, tail: int = 4) -> str:
    value = str(value)
    return value if len(value) <= head + tail + 1 else f"{value[:head]}…{value[-tail:]}"


def _hex(h) -> str:
    h = h.hex() if hasattr(h, "hex") else str(h)
    return h if h.startswith("0x") else "0x" + h


def _time(w3, block_number: int) -> str:
    ts = w3.eth.get_block(block_number)["timestamp"]
    return datetime.fromtimestamp(ts).strftime("%H:%M:%S")


# --------------------------------------------------------------- activity
def student_activity(chain, wallet: str, events: list[str], perks: list[str]) -> list[dict]:
    """Check-ins and redemptions for one wallet, newest first, from contract logs."""
    names = {to_id(n): n for n in [*events, *perks]}
    rows = []
    for log in chain.checkin.events.CheckedIn().get_logs(from_block=0, argument_filters={"student": wallet}):
        rows.append({"kind": "earn", "name": names.get(log.args.eventId, "Event"), "amount": log.args.reward,
                     "block": log.blockNumber, "tx": _hex(log.transactionHash)})
    for log in chain.perks.events.PerkUnlocked().get_logs(from_block=0, argument_filters={"student": wallet}):
        rows.append({"kind": "spend", "name": names.get(log.args.perkId, "Perk"), "amount": log.args.price,
                     "block": log.blockNumber, "tx": _hex(log.transactionHash)})
    for log in chain.pass_.events.PassRevoked().get_logs(from_block=0, argument_filters={"student": wallet}):
        rows.append({"kind": "revoke", "name": "Student Pass revoked", "amount": 0,
                     "block": log.blockNumber, "tx": _hex(log.transactionHash)})
    for row in rows:
        row["time"] = _time(chain.w3, row["block"])
    return sorted(rows, key=lambda r: r["block"], reverse=True)


def supply_timeline(chain) -> list[dict]:
    """Cumulative minted / burned / outstanding after every TALK movement."""
    minted = burned = 0
    points = [{"step": 0, "block": 0, "Minted": 0, "Burned": 0, "Outstanding": 0}]
    for log in chain.token.events.Transfer().get_logs(from_block=0):
        if log.args["from"] == ZERO:
            minted += log.args.value
        elif log.args["to"] == ZERO:
            burned += log.args.value
        else:
            continue
        points.append({"step": len(points), "block": log.blockNumber, "Minted": minted, "Burned": burned, "Outstanding": minted - burned})
    return points


FUNCTION_LABELS = {
    "deploy": ("Contract deployed", "📦"),
    "issue": ("Student Pass issued", "🪪"), "revoke": ("Student Pass revoked", "⛔"),
    "createEvent": ("Event created", "📅"), "authorizeGate": ("Door scanner authorised", "🚪"),
    "checkIn": ("Check-in · TALK minted", "✅"), "createPerk": ("Perk listed", "🏷️"),
    "unlock": ("Perk redeemed · TALK burned", "🔥"), "grantRole": ("Permission granted", "🔑"),
    "transfer": ("TALK transfer", "↔️"), "closeEvent": ("Event closed", "🔒"),
}


def transactions(chain, wallets: dict[str, str]) -> list[dict]:
    """Every transaction sent through CampusChain, decoded into plain language."""
    by_address = {
        chain.pass_.address: ("StudentPass", chain.pass_), chain.token.address: ("CampusToken", chain.token),
        chain.checkin.address: ("EventCheckIn", chain.checkin), chain.perks.address: ("Perks", chain.perks),
    }
    who = {w.lower(): name for name, w in wallets.items()}
    rows = []
    for receipt in [*chain.deployment_receipts.values(), *chain.receipts]:
        tx = chain.w3.eth.get_transaction(receipt.transactionHash)
        contract_name, contract = by_address.get(tx["to"], ("Unknown", None))
        fn = "unknown"
        if tx["to"] is None:
            contract_name = by_address.get(receipt.contractAddress, ("Unknown", None))[0]
            fn = "deploy"
        elif contract is not None:
            try:
                fn = contract.decode_function_input(tx["input"])[0].fn_name
            except Exception:
                pass
        label, icon = FUNCTION_LABELS.get(fn, (fn, "•"))
        rows.append({
            "block": receipt.blockNumber, "icon": icon, "action": label, "function": fn + "()",
            "contract": contract_name, "from": who.get(tx["from"].lower(), short(tx["from"])),
            "gas": receipt.gasUsed, "status": "Success" if receipt.status == 1 else "Reverted",
            "tx": _hex(receipt.transactionHash),
        })
    return sorted(rows, key=lambda r: r["block"], reverse=True)


# --------------------------------------------------------------- Veil trace
@dataclass
class Candidate:
    student_id: str
    distance: float
    granted: bool
    reason: str


@dataclass
class ScanTrace:
    raw: np.ndarray
    live: np.ndarray
    protected: np.ndarray | None
    integrity: bool
    candidates: list[Candidate]
    best: Candidate | None
    pass_valid: bool | None
    already: bool | None
    new_blocks: list = field(default_factory=list)
    result: object = None


def traced_scan(campus, sid: str, event: str | None) -> ScanTrace:
    # Identical to DemoCampus.scan: same raw template choice, same RNG, same Door.scan.
    raw = campus.raw[sid] if sid in campus.raw else templates.simulated_template(999)
    live = templates.live_capture(raw, rng=campus.rng)

    matcher, veil = campus.matcher, campus.matcher.veil
    integrity = veil.ledger.verify_chain()
    candidates = []
    for cid, wallet in getattr(matcher, "_wallets", {}).items():
        check = veil.verify(wallet, live, matcher.gate, log=False)  # read-only: log=False
        candidates.append(Candidate(cid, check.distance, check.granted, check.reason))
    finite = [c for c in candidates if np.isfinite(c.distance)]
    best = min(finite, key=lambda c: c.distance) if finite else None
    protected = None
    if best is not None:
        protected = templates.protect(live, matcher._wallets[best.student_id].salt)

    pass_valid = already = None
    if best is not None and best.granted:
        wallet = campus.registry.wallet_of(best.student_id)
        if wallet:
            pass_valid = campus.chain.is_valid(wallet)
            if event and pass_valid:
                already = campus.chain.already_checked_in(event, wallet)

    before = len(veil.ledger.blocks)
    result = campus.door.scan(live, event)
    trace = ScanTrace(raw, live, protected, integrity, candidates, best, pass_valid, already,
                      veil.ledger.blocks[before:], result)
    return trace


def veil_did(campus, sid: str) -> str | None:
    wallet = getattr(campus.matcher, "_wallets", {}).get(sid)
    return wallet.did if wallet else None


def veil_active(campus, sid: str) -> bool:
    did = veil_did(campus, sid)
    ledger = campus.matcher.veil.ledger
    return bool(did and ledger.verify_chain() and ledger.active_commitment(did))
