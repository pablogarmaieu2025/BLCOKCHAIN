"""Synthetic UI state and rendering regression checks; no public network."""
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from gateway.demo_campus import DemoCampus
from ui import insights, catalog
from gateway import to_id

ROOT = Path(__file__).resolve().parents[1]


def test_ui_trace_uses_real_receipts_and_supply():
    campus = DemoCampus()
    chain = campus.chain
    trace = insights.traced_scan(campus, "sara", "SG debate")
    assert trace.best.student_id == "sara" and trace.result.tokens_earned == 100
    assert trace.integrity and trace.pass_valid and trace.result.tx_hash
    assert insights.traced_scan(campus, "sara", "SG debate").result.tokens_earned == 0
    assert insights.traced_scan(campus, "sara", "Climate talk").result.tokens_earned == 100
    chain.unlock_perk(campus.perk, campus.sara)
    assert insights.supply_timeline(chain)[-1]["Outstanding"] == 0
    assert insights.supply_timeline(chain)[-1]["Minted"] == 200
    assert insights.supply_timeline(chain)[-1]["Burned"] == 200
    assert insights.perk_info(chain, campus.perk)["remaining"] == 49
    activity = insights.student_activity(chain, campus.sara, campus.events, campus.perks)
    assert [row["kind"] for row in activity] == ["spend", "earn", "earn"]
    txs = insights.transactions(chain, {"Sara": campus.sara, "Gate": campus.gate, "Admin": campus.admin})
    assert len([r for r in txs if r["function"] == "deploy()"]) == 4
    assert any(r["function"] == "checkIn()" and r["from"] == "Gate" for r in txs)
    assert any(r["function"] == "unlock()" and r["from"] == "Sara" for r in txs)
    campus.revoke("sara")
    assert not insights.veil_active(campus, "sara")
    assert not insights.traced_scan(campus, "sara", "Hackathon").result.granted


def test_event_card_availability_matches_chain():
    campus = DemoCampus()
    chain = campus.chain
    chain.create_event("short", 100, capacity=1, duration=60)
    assert insights.event_info(chain, "short")["open"]
    assert insights.event_info(chain, "short")["gate_authorized"]
    chain.check_in("short", campus.sara)
    assert not insights.event_info(chain, "short")["open"]
    chain.create_event("expires", 100, duration=60)
    chain.w3.provider.ethereum_tester.time_travel(chain.w3.eth.get_block("latest")["timestamp"] + 61)
    assert not insights.event_info(chain, "expires")["open"]
    chain.create_event("gate off", 100)
    chain._tx(chain.checkin.functions.authorizeGate(to_id("gate off"), campus.gate, False), campus.admin)
    assert not insights.event_info(chain, "gate off")["gate_authorized"]


@pytest.mark.parametrize("page", ["home", "pass", "events", "rewards", "scan", "admin", "ledger"])
def test_render_page(page):
    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=45)
    app.session_state["page"] = page
    app.run()
    assert not app.exception, [str(err) for err in app.exception]
    assert app.session_state["page"] == page
    campus = app.session_state["campus"]
    assert campus.chain.total_supply() == 0
    for name, price, supply in catalog.EXTRA_PERKS:
        info = insights.perk_info(campus.chain, name)
        assert info["price"] == price and info["supply"] == supply
