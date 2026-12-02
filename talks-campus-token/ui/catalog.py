"""Display-only metadata for the synthetic demo.

Nothing here is stored on-chain: rewards, capacity, prices and inventory are
always read from the contracts. These entries only add human-friendly names,
descriptions and artwork so the demo reads like a product.
"""

STUDENTS = {
    "sara": {"name": "Sara Martín", "programme": "Bachelor in Business Administration · Year 2",
             "student_no": "S-24-0142", "color": "#7C3AED"},
    "marco": {"name": "Marco Rossi", "programme": "Bachelor in Computer Science & AI · Year 1",
              "student_no": "S-25-0387", "color": "#0EA5E9"},
    "lucas": {"name": "Lucas Weber", "programme": "Master in Management · Year 1",
              "student_no": "S-25-1120", "color": "#F97316"},
}

EVENTS = {
    "SG debate": {
        "title": "Student Government Debate", "category": "Civic", "emoji": "🎙️",
        "when": "Tue · 18:30", "where": "Auditorium A", "host": "Student Government",
        "blurb": "Candidates face off on campus life, budgets and the student agenda. Bring your questions — the floor is open.",
        "gradient": "linear-gradient(135deg,#4F46E5,#7C3AED)",
    },
    "Climate talk": {
        "title": "Climate & Business talk", "category": "Sustainability", "emoji": "🌍",
        "when": "Wed · 13:00", "where": "Room 2.14", "host": "talks. × Net Impact Club",
        "blurb": "How companies are pricing carbon and what it means for your first job. 40-minute talk plus live Q&A.",
        "gradient": "linear-gradient(135deg,#059669,#22D3EE)",
    },
    "Hackathon": {
        "title": "Weekend Hackathon", "category": "Tech", "emoji": "💻",
        "when": "Sat · 10:00", "where": "Innovation Lab", "host": "Tech Club",
        "blurb": "24 hours, teams of four, one campus problem to solve. Mentors, pizza and a demo stage at the end.",
        "gradient": "linear-gradient(135deg,#F97316,#E11D48)",
    },
}

PERKS = {
    "Priority talks ticket": {
        "emoji": "🎟️", "blurb": "Skip the queue and get a reserved front-row seat at the next headline talks. session.",
        "tint": "#EEF0FF", "category": "Experiences",
    },
    "Campus café coffee": {
        "emoji": "☕", "blurb": "One free specialty coffee at the campus café. Perfect between back-to-back classes.",
        "tint": "#FFF4DC", "category": "Food & drink",
    },
    "Study room booking": {
        "emoji": "📚", "blurb": "Reserve a group study room for three hours, even during exam season.",
        "tint": "#E3F7EF", "category": "Campus life",
    },
    "Limited-edition hoodie": {
        "emoji": "🧥", "blurb": "The members-only talks. hoodie. Only given to the most active students on campus.",
        "tint": "#FDE8EE", "category": "Merch",
    },
}

# Extra marketplace inventory created on the local chain when the app starts
# (name, price in TALK, inventory). The original fixture perk is unchanged.
EXTRA_PERKS = [("Campus café coffee", 50, 200), ("Study room booking", 100, 30), ("Limited-edition hoodie", 300, 20)]

GRADIENTS = [
    "linear-gradient(135deg,#0EA5E9,#6366F1)", "linear-gradient(135deg,#D946EF,#F43F5E)",
    "linear-gradient(135deg,#14B8A6,#84CC16)", "linear-gradient(135deg,#334155,#6366F1)",
]

TIERS = [  # (min reputation, name, emoji, colour)
    (0, "Newcomer", "🌱", "#E3F7EF"),
    (1, "Regular", "⭐", "#EEF0FF"),
    (3, "Insider", "🔥", "#FFF4DC"),
    (5, "Ambassador", "🏆", "#FDE8EE"),
]


def student(sid: str) -> dict:
    return STUDENTS.get(sid, {"name": sid.title(), "programme": "Synthetic student", "student_no": "S-00-0000", "color": "#64748B"})


def event(name: str, custom: dict | None = None) -> dict:
    if name in EVENTS:
        return EVENTS[name]
    custom = custom or {}
    return {
        "title": name, "category": custom.get("category", "Community"), "emoji": custom.get("emoji", "✨"),
        "when": custom.get("when", "Coming up"), "where": custom.get("where", "On campus"),
        "host": custom.get("host", "Campus organiser"),
        "blurb": custom.get("blurb") or "A new campus event. Check in with Veil at the door to earn TALK.",
        "gradient": GRADIENTS[sum(map(ord, name)) % len(GRADIENTS)],
    }


def perk(name: str, custom: dict | None = None) -> dict:
    if name in PERKS:
        return PERKS[name]
    custom = custom or {}
    return {"emoji": custom.get("emoji", "🎁"), "blurb": custom.get("blurb") or "A new campus perk.",
            "tint": "#F0F1F7", "category": custom.get("category", "Perk")}


def tier(reputation: int):
    current, nxt = TIERS[0], None
    for i, t in enumerate(TIERS):
        if reputation >= t[0]:
            current = t
            nxt = TIERS[i + 1] if i + 1 < len(TIERS) else None
    return current, nxt
