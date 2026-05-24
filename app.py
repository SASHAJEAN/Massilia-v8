import streamlit as st
import random
from datetime import datetime

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Massilia 🌊",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Global CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;1,700&family=DM+Sans:wght@400;500;600;700&display=swap');

:root {
  --blue:   #29B6F6;
  --yellow: #F5B800;
  --beige:  #FDF6EC;
  --dark:   #1A1A2E;
  --coral:  #E8704A;
  --text:   #2C2C3E;
  --muted:  #888898;
}

html, body, [data-testid="stAppViewContainer"] {
  background: #F0EDE6 !important;
  font-family: 'DM Sans', sans-serif;
  color: var(--text);
}

/* hide default streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stSidebar"] { display: none; }
[data-testid="stDecoration"] { display: none; }

.block-container {
  padding: 0 !important;
  max-width: 100% !important;
}

/* ── hero ── */
.hero {
  background: linear-gradient(155deg, #29B6F6 0%, #0277BD 100%);
  padding: 3.5rem 2rem 4rem;
  text-align: center;
  position: relative;
  overflow: hidden;
}
.hero::before {
  content:"";
  position:absolute; inset:0;
  background-image: repeating-linear-gradient(45deg,
    rgba(255,255,255,0.05) 0, rgba(255,255,255,0.05) 1px,
    transparent 0, transparent 20px);
  pointer-events:none;
}
.hero-logo {
  font-family:'Playfair Display',serif;
  font-size:3.2rem; font-style:italic; font-weight:700;
  color:#fff; letter-spacing:-1px; margin:0;
}
.hero-sub {
  font-size:.75rem; letter-spacing:3px;
  color:rgba(255,255,255,.65); margin-top:4px;
}
.hero-tagline {
  font-size:1.55rem; font-weight:700; color:#fff;
  margin-top:1.25rem; line-height:1.35;
}
.hero-tagline em { color:#F5B800; font-style:normal; }
.hero-desc {
  font-size:.9rem; color:rgba(255,255,255,.82);
  margin-top:.75rem; line-height:1.65; max-width:520px; margin-inline:auto;
}
.hero-pills {
  display:flex; gap:.6rem; flex-wrap:wrap;
  justify-content:center; margin-top:1.25rem;
}
.hero-pill {
  background:rgba(255,255,255,.18); border:1px solid rgba(255,255,255,.3);
  border-radius:999px; padding:6px 16px; font-size:.78rem; color:#fff;
}

/* ── nav tabs ── */
.nav-row {
  display:flex; gap:.5rem; flex-wrap:wrap;
  padding:1rem 1.5rem .5rem; background:#fff;
  border-bottom:1px solid rgba(0,0,0,.07);
  position:sticky; top:0; z-index:99;
}
.stButton > button {
  font-family:'DM Sans',sans-serif !important;
  font-weight:600 !important; border-radius:999px !important;
  font-size:.82rem !important;
  transition:all .18s !important;
}

/* ── section card ── */
.card {
  background:#fff; border-radius:16px;
  padding:1.4rem 1.6rem; margin-bottom:1rem;
  border:0.5px solid rgba(0,0,0,.08);
  box-shadow:0 2px 12px rgba(0,0,0,.06);
}
.card-title {
  font-size:1rem; font-weight:700; color:var(--text);
  margin-bottom:.75rem;
}

/* ── place cards ── */
.place-grid { display:grid; grid-template-columns:repeat(auto-fill,minmax(220px,1fr)); gap:1rem; margin-top:.75rem; }
.place-card {
  background:#fff; border-radius:14px; overflow:hidden;
  border:.5px solid rgba(0,0,0,.08);
  box-shadow:0 2px 8px rgba(0,0,0,.06);
  transition:transform .15s, box-shadow .15s;
}
.place-card:hover { transform:translateY(-3px); box-shadow:0 6px 18px rgba(0,0,0,.1); }
.place-img {
  height:90px; display:flex; align-items:center;
  justify-content:center; font-size:2.4rem;
}
.place-body { padding:.75rem; }
.place-name { font-size:.85rem; font-weight:700; color:var(--text); }
.place-dist { font-size:.72rem; color:var(--muted); margin-top:2px; }
.place-tags { display:flex; gap:4px; margin-top:6px; flex-wrap:wrap; }
.place-tag {
  font-size:.65rem; padding:2px 8px; border-radius:999px;
  background:#FDF6EC; border:.5px solid rgba(0,0,0,.1); color:var(--text);
}
.place-meta { display:flex; gap:8px; margin-top:6px; }
.price { font-size:.75rem; font-weight:700; color:#E8704A; }
.rating { font-size:.75rem; font-weight:600; color:#F5B800; }

/* ── ai result bubble ── */
.ai-bubble {
  background:#fff; border-radius:18px 18px 18px 4px;
  padding:1rem 1.2rem; border:.5px solid rgba(0,0,0,.08);
  box-shadow:0 2px 10px rgba(0,0,0,.07);
  font-size:.88rem; line-height:1.65; color:var(--text);
  margin-top:.75rem;
}
.ai-top-pick {
  background:linear-gradient(135deg,#FFF9E0,#FFFDE7);
  border-radius:14px; padding:1rem 1.2rem;
  border:.5px solid #F5B800; margin-top:.75rem;
}
.atp-kicker { font-size:.65rem; font-weight:700; color:#29B6F6; letter-spacing:1px; margin-bottom:.4rem; }
.atp-name { font-size:1rem; font-weight:700; color:var(--text); }
.atp-desc { font-size:.8rem; color:var(--muted); margin-top:3px; }
.atp-badges { display:flex; gap:.4rem; flex-wrap:wrap; margin-top:.6rem; }
.atp-badge {
  font-size:.7rem; padding:3px 10px; border-radius:999px; font-weight:600;
}
.b-blue  { background:#E3F2FD; color:#0277BD; }
.b-yell  { background:#FFF8E1; color:#E65100; }
.b-green { background:#E8F5E9; color:#2E7D32; }

/* ── personas ── */
.persona-grid { display:grid; grid-template-columns:repeat(auto-fill,minmax(200px,1fr)); gap:1rem; margin-top:.75rem; }
.persona-card {
  background:var(--beige); border-radius:14px; padding:1rem;
  border:.5px solid rgba(0,0,0,.08); text-align:center;
}
.persona-avatar { font-size:2rem; margin-bottom:.4rem; }
.persona-name { font-size:.88rem; font-weight:700; color:var(--text); }
.persona-role { font-size:.72rem; color:var(--muted); margin-top:2px; }
.persona-tags { display:flex; gap:4px; justify-content:center; flex-wrap:wrap; margin-top:.6rem; }

/* ── pitch deck ── */
.slide {
  background:#fff; border-radius:16px; padding:1.5rem;
  border:.5px solid rgba(0,0,0,.08);
  box-shadow:0 2px 12px rgba(0,0,0,.06);
  margin-bottom:.75rem;
}
.slide-num { font-size:.68rem; font-weight:700; color:#29B6F6; letter-spacing:1px; }
.slide-title { font-size:1.05rem; font-weight:700; color:var(--text); margin-top:4px; }
.slide-body  { font-size:.83rem; color:var(--muted); margin-top:.4rem; line-height:1.65; }

/* ── competitor matrix ── */
.matrix-table { width:100%; border-collapse:collapse; font-size:.82rem; }
.matrix-table th {
  background:#1A1A2E; color:#fff; padding:10px 14px; text-align:left; font-weight:600;
}
.matrix-table td { padding:9px 14px; border-bottom:.5px solid rgba(0,0,0,.07); }
.matrix-table tr:nth-child(even) td { background:#FAFAFA; }
.matrix-table tr.highlight td { background:#FFF9E0; font-weight:600; }
.dot-yes   { color:#2E7D32; font-weight:700; }
.dot-no    { color:#C62828; font-weight:700; }
.dot-part  { color:#F57C00; font-weight:700; }

/* ── DB schema ── */
.schema-block {
  background:#1A1A2E; color:#E0E0E0; border-radius:12px;
  padding:1rem 1.2rem; font-family:monospace; font-size:.78rem;
  line-height:1.7; margin-bottom:.6rem; overflow-x:auto;
}
.schema-block .kw  { color:#F5B800; }
.schema-block .tp  { color:#29B6F6; }
.schema-block .cm  { color:#666; }

/* ── arch ── */
.arch-row { display:flex; gap:.6rem; flex-wrap:wrap; margin-top:.6rem; }
.arch-pill {
  display:flex; align-items:center; gap:.4rem;
  background:#fff; border-radius:10px;
  padding:.4rem .85rem; border:.5px solid rgba(0,0,0,.1);
  font-size:.78rem; font-weight:600; color:var(--text);
}
.arch-dot { width:9px; height:9px; border-radius:50%; }

/* ── badge cards ── */
.badge-grid { display:grid; grid-template-columns:repeat(auto-fill,minmax(110px,1fr)); gap:.6rem; margin-top:.6rem; }
.badge-card {
  background:var(--beige); border-radius:12px; padding:.75rem;
  text-align:center; border:.5px solid rgba(0,0,0,.07);
}
.badge-icon { font-size:1.6rem; }
.badge-name { font-size:.7rem; font-weight:700; color:var(--text); margin-top:4px; }
.badge-desc { font-size:.63rem; color:var(--muted); margin-top:2px; }

/* ── onboarding steps ── */
.step-row { display:flex; gap:1rem; flex-wrap:wrap; margin-top:.75rem; }
.step-card {
  flex:1; min-width:140px; background:var(--beige);
  border-radius:14px; padding:1rem; border:.5px solid rgba(0,0,0,.08); text-align:center;
}
.step-num {
  width:30px; height:30px; border-radius:50%; background:#29B6F6;
  color:#fff; font-weight:700; font-size:.85rem;
  display:flex; align-items:center; justify-content:center; margin:0 auto .6rem;
}
.step-title { font-size:.82rem; font-weight:700; color:var(--text); }
.step-desc  { font-size:.72rem; color:var(--muted); margin-top:3px; line-height:1.5; }

/* ── revenue bars ── */
.rev-row { display:flex; align-items:center; gap:.75rem; margin-bottom:.5rem; }
.rev-label { font-size:.78rem; font-weight:600; color:var(--text); min-width:130px; }
.rev-bar-wrap { flex:1; background:#F0EDE6; border-radius:999px; height:10px; }
.rev-bar { height:10px; border-radius:999px; }
.rev-pct { font-size:.75rem; color:var(--muted); min-width:36px; text-align:right; }

/* ── footer ── */
.footer {
  text-align:center; padding:2rem 1rem;
  font-size:.78rem; color:var(--muted);
  border-top:.5px solid rgba(0,0,0,.08); margin-top:1.5rem;
}
</style>
""", unsafe_allow_html=True)

# ── Data ──────────────────────────────────────────────────────────────────────
PLACES = [
    {"name":"Bar de la Marine",      "cat":"pastis",  "district":"Vieux-Port",   "price":2, "rating":4.8, "dist":"200m",  "emoji":"🥂", "tags":["Sunset","Terrace","Electro"], "bg":"#FFF9C4"},
    {"name":"L'Escale Borely",       "cat":"sunset",  "district":"Plage Borely", "price":2, "rating":4.6, "dist":"1.8km", "emoji":"🏖️", "tags":["Beach","DJ","Happy Hour"],    "bg":"#E3F2FD"},
    {"name":"Le Café Julien",        "cat":"music",   "district":"Cours Julien", "price":1, "rating":4.9, "dist":"900m",  "emoji":"🎸", "tags":["Live Music","Jazz","Local"],   "bg":"#F3E5F5"},
    {"name":"Chez Etienne",          "cat":"panisse", "district":"Le Panier",    "price":1, "rating":5.0, "dist":"600m",  "emoji":"🥘", "tags":["Local","Cheap","Legendary"],  "bg":"#FFF3E0"},
    {"name":"La Friche Belle de Mai","cat":"panisse", "district":"Belle de Mai", "price":2, "rating":4.7, "dist":"2.1km", "emoji":"🌿", "tags":["Artsy","Terrace","Events"],   "bg":"#E8F5E9"},
    {"name":"Vallon des Auffes",     "cat":"sunset",  "district":"Endoume",      "price":3, "rating":4.9, "dist":"1.2km", "emoji":"🌅", "tags":["Hidden Gem","Romantic"],      "bg":"#E1F5FE"},
    {"name":"Le Panier Tapas",       "cat":"tapas",   "district":"Le Panier",    "price":2, "rating":4.5, "dist":"500m",  "emoji":"🫒", "tags":["Tapas","Rosé","View"],        "bg":"#FCE4EC"},
    {"name":"Chez Fonfon",           "cat":"bouillabaisse","district":"Malmousque","price":3,"rating":4.8,"dist":"2km",  "emoji":"🐟", "tags":["Bouillabaisse","Classic"],    "bg":"#FFF3E0"},
]

PERSONAS = [
    {"name":"Julien, 22",  "role":"AMU Student",     "emoji":"🎓", "tags":["Budget €","Pastis","Cours Julien","Student nights"]},
    {"name":"Amélie, 28",  "role":"Freelance Designer","emoji":"💻","tags":["Vibe first","Artsy spots","Local tips","€€"]},
    {"name":"Marco, 34",   "role":"German Expat",    "emoji":"🌍", "tags":["Authentic","No tourist traps","Sea view","€€"]},
    {"name":"Sofia, 26",   "role":"Tourist (3 days)","emoji":"🗺️", "tags":["Hidden gems","Instagram spots","€€","Seafood"]},
]

BADGES = [
    {"icon":"🥂","name":"Pastis Pro",    "desc":"10 pastis bars visited"},
    {"icon":"🌅","name":"Sunset Chaser", "desc":"5 sunset spots saved"},
    {"icon":"🗺️","name":"Explorer",      "desc":"All districts unlocked"},
    {"icon":"🥘","name":"Panisse Fan",   "desc":"Tried 3 panisse spots"},
    {"icon":"🎸","name":"Night Owl",     "desc":"Out after midnight x5"},
    {"icon":"📸","name":"Contributor",   "desc":"10 photos uploaded"},
    {"icon":"⭐","name":"Top Reviewer",  "desc":"20 reviews written"},
    {"icon":"🏆","name":"Marseillais",   "desc":"Local legend status"},
]

MOODS   = ["😎 Chill","🔥 Party","❤️ Romantic","🎒 Solo","👨‍👩‍👧 Family","🧘 Zen","🎨 Creative"]
BUDGETS = ["€ Under €10","€€ €10–25","€€€ €25–50","€€€€ No limit"]
VIBES   = ["🌊 Beach","🌆 City","🌿 Hidden","🎵 Music","🍽️ Food","🌅 Sunset","🎭 Cultural"]
GROUPS  = ["Solo","Couple (date)","Friends (2–4)","Big group (5+)","Family with kids"]

PITCH_SLIDES = [
    ("01","The Problem","Tourists and students in Marseille rely on generic apps (TripAdvisor, Google Maps) that ignore budget constraints, local culture, and personal mood. The authentic Marseille experience is invisible online."),
    ("02","Our Solution","Massilia is an AI-powered lifestyle discovery app that recommends the perfect Marseillais experience based on your mood, budget, vibe, and who you're with. Hyper-local. Community-driven. Always authentic."),
    ("03","Market Opportunity","TAM: €4.2B French food-tech market. SAM: 850K annual tourists + 80K+ AMU students + 800K Marseille residents. Beachhead: 18–35 segment with high mobile usage and social sharing behaviour."),
    ("04","Unique Positioning","Only platform combining: High AI personalization + Budget awareness. No competitor serves Marseille's student/local/tourist mix with mood-first discovery. We own the intersection."),
    ("05","Business Model","Freemium subscription (€4.99/mo Premium). Venue partnerships & featured listings (€29–99/mo). Event promotion & apéro night ticketing. Future: affiliate commissions & branded content."),
    ("06","Traction Plan","Month 1–3: 500 beta users via AMU student unions. Month 6: 5,000 MAU. Year 1: 25,000 MAU, 15 venue partners, first revenue. Year 2: expand to Nice, Montpellier, Toulon."),
    ("07","The Team","[Founder] — Product & Vision. [CTO] — AI & Backend. [Designer] — Brand & UX. [Growth] — Community & Partnerships. Advisors from Marseille's hospitality and tech ecosystem."),
    ("08","The Ask","Raising €350K seed round. Use of funds: 50% product/tech, 25% growth/marketing, 15% ops, 10% legal/admin. 18-month runway to reach profitability on subscription revenue alone."),
]

COMPETITORS = [
    {"name":"TripAdvisor",  "ai":"✅","budget":"❌","local":"❌","mood":"❌","student":"❌","marseille":"⚠️"},
    {"name":"Google Maps",  "ai":"⚠️","budget":"❌","local":"❌","mood":"❌","student":"❌","marseille":"⚠️"},
    {"name":"Yelp",         "ai":"⚠️","budget":"⚠️","local":"❌","mood":"❌","student":"❌","marseille":"❌"},
    {"name":"Facebook Groups","ai":"❌","budget":"✅","local":"✅","mood":"❌","student":"✅","marseille":"⚠️"},
    {"name":"Massilia ✦",   "ai":"✅","budget":"✅","local":"✅","mood":"✅","student":"✅","marseille":"✅"},
]

DB_TABLES = {
    "places": [
        ("id","uuid","PRIMARY KEY"),
        ("name","text","NOT NULL"),
        ("category","text","pastis | panisse | sunset | beach | music"),
        ("district","text","Vieux-Port, Le Panier…"),
        ("price_level","int","1 = €  2 = €€  3 = €€€"),
        ("rating","numeric","0.0 – 5.0"),
        ("lat / lng","numeric","GPS coordinates"),
        ("tags","text[]","Array of mood tags"),
        ("created_at","timestamptz","auto"),
    ],
    "profiles": [
        ("id","uuid","References auth.users"),
        ("username","text","UNIQUE"),
        ("budget_pref","int","1–3"),
        ("vibe_pref","text",""),
        ("badges","text[]","Earned badge IDs"),
        ("created_at","timestamptz","auto"),
    ],
    "reviews": [
        ("id","uuid","PRIMARY KEY"),
        ("place_id","uuid","FK → places"),
        ("user_id","uuid","FK → profiles"),
        ("rating","int","1–5"),
        ("body","text","Review text"),
        ("photo_url","text","Cloudinary URL"),
        ("created_at","timestamptz","auto"),
    ],
}

REVENUE_STREAMS = [
    ("Premium subscriptions", "#29B6F6", 40),
    ("Venue partnerships",    "#F5B800", 30),
    ("Event ticketing",       "#E8704A", 18),
    ("Affiliate / content",   "#66BB6A", 12),
]

ONBOARDING_STEPS = [
    ("1","Pick your vibe","Choose mood, budget, and group type to personalise your feed instantly."),
    ("2","Explore the map","Browse Marseille's districts. Filter by category, price, or time of day."),
    ("3","Ask the AI","Describe your perfect moment in plain language. Get spot-on recommendations."),
    ("4","Save & share","Build your personal Marseille guide. Share lists with friends."),
    ("5","Earn badges","Unlock Pastis Pro, Sunset Chaser, Marseillais Legend and more."),
]

# ── Recommendation engine (pure Python) ──────────────────────────────────────
def recommend(mood, budget, vibe, group, extras=""):
    budget_map = {"€ Under €10": 1, "€€ €10–25": 2, "€€€ €25–50": 3, "€€€€ No limit": 3}
    max_price = budget_map.get(budget, 2)

    candidates = [p for p in PLACES if p["price"] <= max_price]

    vibe_lower = vibe.lower()
    mood_lower = mood.lower()
    extras_lower = extras.lower()

    def score(p):
        s = 0
        tags_lower = [t.lower() for t in p["tags"]]
        cat = p["cat"]
        if "beach" in vibe_lower and ("beach" in cat or "beach" in tags_lower): s += 3
        if "sunset" in vibe_lower and ("sunset" in cat or "sunset" in tags_lower): s += 3
        if "music" in vibe_lower and ("music" in cat or any("music" in t or "dj" in t or "jazz" in t for t in tags_lower)): s += 3
        if "hidden" in vibe_lower and "hidden" in " ".join(tags_lower): s += 2
        if "food" in vibe_lower and cat in ("panisse","tapas","bouillabaisse"): s += 2
        if "party" in mood_lower and any(k in tags_lower for k in ["electro","dj","night"]): s += 2
        if "romantic" in mood_lower and ("romantic" in tags_lower or "sunset" in cat): s += 3
        if "chill" in mood_lower and any(k in tags_lower for k in ["sunset","terrace","local"]): s += 2
        if "panisse" in extras_lower and cat == "panisse": s += 5
        if "pastis" in extras_lower and cat == "pastis": s += 5
        if "tapas" in extras_lower and cat == "tapas": s += 5
        if "student" in extras_lower or "cheap" in extras_lower: s += (3 - p["price"])
        if "family" in group.lower() and p["price"] <= 2: s += 1
        s += p["rating"] * 0.5
        s += random.uniform(0, 0.5)
        return s

    scored = sorted(candidates, key=score, reverse=True)
    return scored[:3] if scored else PLACES[:3]

# ── Session state ──────────────────────────────────────────────────────────────
if "tab"          not in st.session_state: st.session_state.tab          = "home"
if "saved"        not in st.session_state: st.session_state.saved        = []
if "reviews"      not in st.session_state: st.session_state.reviews      = []
if "ai_results"   not in st.session_state: st.session_state.ai_results   = []
if "ai_submitted" not in st.session_state: st.session_state.ai_submitted = False
if "filter_cat"   not in st.session_state: st.session_state.filter_cat   = "All"

# ── Hero ───────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <p class="hero-logo">Massilia</p>
  <p class="hero-sub">PANIS · PASTIS · FOUGASSE</p>
  <p class="hero-tagline">Discover Marseille like a <em>local.</em></p>
  <p class="hero-desc">AI-powered recommendations for pastis bars, panisse spots, hidden gems &amp; sunset apéros — based on your mood, budget &amp; vibe.</p>
  <div class="hero-pills">
    <span class="hero-pill">✨ AI-powered</span>
    <span class="hero-pill">📍 Hyperlocal</span>
    <span class="hero-pill">💸 Budget-aware</span>
    <span class="hero-pill">🌊 Marseille-only</span>
  </div>
</div>
""", unsafe_allow_html=True)

# ── Nav ────────────────────────────────────────────────────────────────────────
TABS = {
    "home":       "🏠 Home",
    "ai":         "✨ AI Concierge",
    "explore":    "🗺️ Explore",
    "pitch":      "📊 Pitch Deck",
    "business":   "💼 Business Model",
    "compete":    "⚔️ Competitors",
    "personas":   "👥 Personas",
    "onboarding": "🚀 Onboarding",
    "database":   "🗄️ Database",
    "community":  "🏆 Community",
}

cols = st.columns(len(TABS))
for i, (key, label) in enumerate(TABS.items()):
    with cols[i]:
        if st.button(label, key=f"tab_{key}", use_container_width=True,
                     type="primary" if st.session_state.tab == key else "secondary"):
            st.session_state.tab = key
            st.rerun()

st.markdown("<div style='height:.75rem'/>", unsafe_allow_html=True)

# ── Content padding wrapper ───────────────────────────────────────────────────
pad_l, main_col, pad_r = st.columns([0.5, 11, 0.5])

def place_card_html(p):
    price_str = "€" * p["price"]
    tags_html = "".join(f'<span class="place-tag">{t}</span>' for t in p["tags"])
    return f"""
    <div class="place-card">
      <div class="place-img" style="background:{p['bg']}">{p['emoji']}</div>
      <div class="place-body">
        <div class="place-name">{p['name']}</div>
        <div class="place-dist">{p['district']} · {p['dist']}</div>
        <div class="place-tags">{tags_html}</div>
        <div class="place-meta">
          <span class="price">{price_str}</span>
          <span class="rating">★ {p['rating']}</span>
        </div>
      </div>
    </div>"""

with main_col:

    # ════════════════════════════════════════════════════════════════ HOME
    if st.session_state.tab == "home":
        st.markdown("## 🌊 Welcome to Massilia")
        st.markdown("*The mood-first food & lifestyle app for Marseille.*")

        # Mood quick-pick
        st.markdown('<div class="card"><div class="card-title">What\'s your vibe right now?</div>', unsafe_allow_html=True)
        mood_cols = st.columns(len(MOODS))
        chosen_mood = None
        for i, m in enumerate(MOODS):
            with mood_cols[i]:
                if st.button(m, key=f"mood_home_{i}", use_container_width=True):
                    st.session_state.tab = "ai"
                    st.session_state.prefill_mood = m
                    st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

        # Featured tonight
        st.markdown("### 🌅 Featured tonight")
        featured = [p for p in PLACES if p["cat"] in ("pastis", "sunset")]
        cards_html = '<div class="place-grid">' + "".join(place_card_html(p) for p in featured) + "</div>"
        st.markdown(cards_html, unsafe_allow_html=True)

        # Quick stats
        st.markdown("---")
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("🏠 Spots listed",    "247")
        m2.metric("📍 Districts",        "12")
        m3.metric("⭐ Avg rating",       "4.7")
        m4.metric("👥 Beta community",   "500+")

        # AI shortcut banner
        st.markdown("""
        <div style="background:#1A1A2E;border-radius:14px;padding:1.1rem 1.4rem;
                    display:flex;align-items:center;gap:1rem;margin-top:1rem;cursor:pointer;">
          <div style="width:42px;height:42px;background:#F5B800;border-radius:10px;
                      display:flex;align-items:center;justify-content:center;font-size:1.3rem;flex-shrink:0;">✨</div>
          <div>
            <div style="font-size:.7rem;color:rgba(255,255,255,.5);letter-spacing:.5px;">ASK THE AI CONCIERGE</div>
            <div style="font-size:.88rem;color:#fff;font-weight:600;margin-top:2px;">
              "Chill sunset apéro near the sea, pastis under €12"
            </div>
          </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("→ Open AI Concierge", key="home_ai_btn"):
            st.session_state.tab = "ai"
            st.rerun()

    # ════════════════════════════════════════════════════════════════ AI
    elif st.session_state.tab == "ai":
        st.markdown("## ✨ AI Concierge")
        st.markdown("*Describe your perfect Marseille moment — we'll find the spot.*")

        with st.form("ai_form"):
            c1, c2 = st.columns(2)
            with c1:
                prefill = getattr(st.session_state, "prefill_mood", MOODS[0])
                mood    = st.selectbox("😎 Your mood", MOODS,
                                       index=MOODS.index(prefill) if prefill in MOODS else 0)
                budget  = st.selectbox("💸 Budget", BUDGETS)
            with c2:
                vibe  = st.selectbox("🎯 Vibe", VIBES)
                group = st.selectbox("👥 Group type", GROUPS)
            extras = st.text_input("💬 Anything specific?",
                                   placeholder="e.g. panisse, near the sea, electro music, student-friendly…")
            submitted = st.form_submit_button("✨ Find my perfect spot", use_container_width=True, type="primary")

        if submitted:
            with st.spinner("Finding your perfect Marseille spot…"):
                import time; time.sleep(0.8)
                st.session_state.ai_results   = recommend(mood, budget, vibe, group, extras)
                st.session_state.ai_submitted  = True
                if hasattr(st.session_state, "prefill_mood"):
                    del st.session_state.prefill_mood

        if st.session_state.ai_submitted and st.session_state.ai_results:
            results = st.session_state.ai_results
            top     = results[0]
            price_s = "€" * top["price"]
            tags_b  = "".join(f'<span class="atp-badge b-blue">{t}</span>' for t in top["tags"][:2])
            st.markdown(f"""
            <div class="ai-bubble">
              🌊 <strong>Voilà !</strong> Based on your mood and vibe,
              here are the best Marseille spots for you right now.
              My top pick is <strong>{top['name']}</strong> in {top['district']} —
              rated ★ {top['rating']} by locals, budget-friendly at <strong>{price_s}</strong> per person.
              Insider tip: go before sunset for the best terrace spot. <em>Bonne découverte !</em>
            </div>
            """, unsafe_allow_html=True)

            tags_html = "".join(f'<span class="atp-badge b-blue">{t}</span>' for t in top["tags"])
            st.markdown(f"""
            <div class="ai-top-pick">
              <div class="atp-kicker">✨ AI TOP PICK</div>
              <div style="font-size:2rem">{top['emoji']}</div>
              <div class="atp-name">{top['name']}</div>
              <div class="atp-desc">{top['district']} · {top['dist']} · ★ {top['rating']}</div>
              <div class="atp-badges">{tags_html}
                <span class="atp-badge b-green">💸 {price_s}</span>
              </div>
            </div>
            """, unsafe_allow_html=True)

            if len(results) > 1:
                st.markdown("**Also worth checking out:**")
                alt_html = '<div class="place-grid">' + "".join(place_card_html(p) for p in results[1:]) + "</div>"
                st.markdown(alt_html, unsafe_allow_html=True)

            col_s, col_r = st.columns(2)
            with col_s:
                if st.button(f"❤️ Save {top['name']}", use_container_width=True):
                    if top["name"] not in st.session_state.saved:
                        st.session_state.saved.append(top["name"])
                    st.success("Saved to your favourites!")
            with col_r:
                if st.button("🔄 Try again", use_container_width=True):
                    st.session_state.ai_submitted = False
                    st.session_state.ai_results   = []
                    st.rerun()

        # Saved spots
        if st.session_state.saved:
            st.markdown("---")
            st.markdown(f"**❤️ Your saved spots:** {', '.join(st.session_state.saved)}")

    # ════════════════════════════════════════════════════════════════ EXPLORE
    elif st.session_state.tab == "explore":
        st.markdown("## 🗺️ Explore Marseille")
        st.markdown("*Browse all spots by category, price, or rating.*")

        cats = ["All"] + sorted(set(p["cat"] for p in PLACES))
        cat_cols = st.columns(len(cats))
        for i, c in enumerate(cats):
            with cat_cols[i]:
                if st.button(c.title(), key=f"cat_{c}", use_container_width=True,
                             type="primary" if st.session_state.filter_cat == c else "secondary"):
                    st.session_state.filter_cat = c
                    st.rerun()

        col_s, col_p = st.columns(2)
        with col_s: sort_by = st.selectbox("Sort by", ["Rating ↓","Price ↑","Price ↓","Name A–Z"])
        with col_p: max_price = st.slider("Max price level", 1, 3, 3)

        filtered = [p for p in PLACES if
                    (st.session_state.filter_cat == "All" or p["cat"] == st.session_state.filter_cat)
                    and p["price"] <= max_price]

        if sort_by == "Rating ↓":   filtered.sort(key=lambda x: -x["rating"])
        elif sort_by == "Price ↑":  filtered.sort(key=lambda x:  x["price"])
        elif sort_by == "Price ↓":  filtered.sort(key=lambda x: -x["price"])
        elif sort_by == "Name A–Z": filtered.sort(key=lambda x:  x["name"])

        st.markdown(f"**{len(filtered)} spots found**")
        if filtered:
            grid_html = '<div class="place-grid">' + "".join(place_card_html(p) for p in filtered) + "</div>"
            st.markdown(grid_html, unsafe_allow_html=True)
        else:
            st.info("No spots match your filters — try adjusting the price level.")

    # ════════════════════════════════════════════════════════════════ PITCH
    elif st.session_state.tab == "pitch":
        st.markdown("## 📊 Pitch Deck")
        st.markdown("*8-slide investor pitch for Massilia — ready to present.*")
        for num, title, body in PITCH_SLIDES:
            st.markdown(f"""
            <div class="slide">
              <div class="slide-num">SLIDE {num}</div>
              <div class="slide-title">{title}</div>
              <div class="slide-body">{body}</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("### 📈 Year 1–3 Projection")
        proj_data = {
            "Metric":   ["MAU","Venues","MRR (€)","Team size"],
            "Year 1":   ["25 000","15","8 500","4"],
            "Year 2":   ["110 000","80","42 000","12"],
            "Year 3":   ["380 000","250","145 000","28"],
        }
        st.table(proj_data)

    # ════════════════════════════════════════════════════════════════ BUSINESS
    elif st.session_state.tab == "business":
        st.markdown("## 💼 Business Model")

        st.markdown("### Revenue streams")
        for label, color, pct in REVENUE_STREAMS:
            st.markdown(f"""
            <div class="rev-row">
              <div class="rev-label">{label}</div>
              <div class="rev-bar-wrap">
                <div class="rev-bar" style="width:{pct}%;background:{color}"></div>
              </div>
              <div class="rev-pct">{pct}%</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("### Pricing tiers")
        t1, t2, t3 = st.columns(3)
        with t1:
            st.markdown("""<div class="card">
              <div class="card-title">🆓 Free</div>
              <div style="font-size:.8rem;color:var(--muted);line-height:1.7">
              ✅ AI recommendations (5/day)<br>
              ✅ Explore map<br>
              ✅ Community reviews<br>
              ✅ Save up to 10 spots<br>
              ❌ Unlimited AI<br>
              ❌ Itinerary builder<br>
              ❌ Early access spots
              </div>
            </div>""", unsafe_allow_html=True)
        with t2:
            st.markdown("""<div class="card" style="border:2px solid #F5B800">
              <div class="card-title">⭐ Premium — €4.99/mo</div>
              <div style="font-size:.8rem;color:var(--muted);line-height:1.7">
              ✅ Unlimited AI concierge<br>
              ✅ Full AI itinerary builder<br>
              ✅ Early access to hot spots<br>
              ✅ Exclusive badge rewards<br>
              ✅ Offline mode<br>
              ✅ No ads<br>
              ✅ Priority support
              </div>
            </div>""", unsafe_allow_html=True)
        with t3:
            st.markdown("""<div class="card">
              <div class="card-title">🏢 Venue Partner — from €29/mo</div>
              <div style="font-size:.8rem;color:var(--muted);line-height:1.7">
              ✅ Featured placement<br>
              ✅ Verified badge<br>
              ✅ Analytics dashboard<br>
              ✅ Event promotion<br>
              ✅ Push notifications<br>
              ✅ Menu management<br>
              ✅ Customer insights
              </div>
            </div>""", unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("### Unit economics (Year 1 target)")
        ue = {
            "Metric": ["CAC (paid)","CAC (organic)","Monthly ARPU","Churn (monthly)","LTV","LTV/CAC ratio"],
            "Value":  ["€8","€1.20","€2.40","4.5%","€53","6.6×"],
        }
        st.table(ue)

    # ════════════════════════════════════════════════════════════════ COMPETE
    elif st.session_state.tab == "compete":
        st.markdown("## ⚔️ Competitor Analysis")
        st.markdown("*How Massilia fits in the landscape.*")

        headers = ["Platform","AI Recs","Budget Filter","Local Focus","Mood-based","Student UX","Marseille-specific"]
        rows_html = ""
        for comp in COMPETITORS:
            is_us = "massilia" in comp["name"].lower()
            row_class = 'class="highlight"' if is_us else ""
            rows_html += f"""<tr {row_class}>
              <td><strong>{comp['name']}</strong></td>
              <td>{comp['ai']}</td><td>{comp['budget']}</td><td>{comp['local']}</td>
              <td>{comp['mood']}</td><td>{comp['student']}</td><td>{comp['marseille']}</td>
            </tr>"""
        st.markdown(f"""
        <table class="matrix-table">
          <thead><tr>{''.join(f'<th>{h}</th>' for h in headers)}</tr></thead>
          <tbody>{rows_html}</tbody>
        </table>
        <p style="font-size:.75rem;color:var(--muted);margin-top:.5rem">
          ✅ Full &nbsp;⚠️ Partial &nbsp;❌ None
        </p>
        """, unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("### 🎯 Positioning matrix")
        st.markdown("""
        | Axis | Low → | → High |
        |------|-------|--------|
        | **AI level** | Facebook groups, forums | Massilia, TripAdvisor |
        | **Budget focus** | TripAdvisor, Yelp | Massilia, student forums |
        | **Local depth** | Google Maps | Massilia |
        | **Mood-first** | All competitors | **Massilia only** |
        """)
        st.success("✦ Massilia is the **only** player combining High AI + Budget awareness + Mood-first discovery in Marseille.")

    # ════════════════════════════════════════════════════════════════ PERSONAS
    elif st.session_state.tab == "personas":
        st.markdown("## 👥 User Personas")
        st.markdown("*The four people Massilia is built for.*")
        grid_html = '<div class="persona-grid">'
        for p in PERSONAS:
            tags_html = "".join(f'<span class="place-tag">{t}</span>' for t in p["tags"])
            grid_html += f"""
            <div class="persona-card">
              <div class="persona-avatar">{p['emoji']}</div>
              <div class="persona-name">{p['name']}</div>
              <div class="persona-role">{p['role']}</div>
              <div class="persona-tags">{tags_html}</div>
            </div>"""
        grid_html += "</div>"
        st.markdown(grid_html, unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("### 📊 Segment breakdown (Marseille addressable market)")
        seg = {
            "Segment":    ["AMU Students","Young workers (25–32)","Tourists (<30)","Expats","Local foodies"],
            "Size":       ["80 000+","120 000","320 000/yr","15 000","200 000"],
            "Priority":   ["Primary ✦","Secondary","Secondary","Tertiary","Tertiary"],
            "App Usage":  ["Daily","3×/wk","Trip-based","Weekly","Weekly"],
        }
        st.table(seg)

    # ════════════════════════════════════════════════════════════════ ONBOARDING
    elif st.session_state.tab == "onboarding":
        st.markdown("## 🚀 Onboarding Flow")
        st.markdown("*5 steps — user goes from download to first recommendation in under 90 seconds.*")
        steps_html = '<div class="step-row">'
        for num, title, desc in ONBOARDING_STEPS:
            steps_html += f"""
            <div class="step-card">
              <div class="step-num">{num}</div>
              <div class="step-title">{title}</div>
              <div class="step-desc">{desc}</div>
            </div>"""
        steps_html += "</div>"
        st.markdown(steps_html, unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("### 📱 Try the onboarding flow")
        with st.form("onboarding_form"):
            st.markdown("**Step 1 — Pick your vibe**")
            ob_mood   = st.selectbox("Mood",   MOODS,   key="ob_mood")
            ob_budget = st.selectbox("Budget", BUDGETS, key="ob_budget")
            st.markdown("**Step 2 — Tell us about yourself**")
            ob_group = st.selectbox("I usually go out…", GROUPS, key="ob_group")
            ob_fav   = st.multiselect("Favourite experiences", ["Pastis","Panisse","Tapas","Beach bars","Live music","Hidden gems","Bouillabaisse","Sunset spots"], key="ob_fav")
            st.markdown("**Step 3 — Your first recommendation**")
            go = st.form_submit_button("🌊 Generate my Marseille profile", use_container_width=True, type="primary")

        if go:
            extras = " ".join(ob_fav)
            recs   = recommend(ob_mood, ob_budget, ob_fav[0] if ob_fav else "local", ob_group, extras)
            top    = recs[0]
            st.success(f"✅ Profile created! Your first pick: **{top['emoji']} {top['name']}** ({top['district']}) — ★ {top['rating']}")
            st.balloons()

    # ════════════════════════════════════════════════════════════════ DATABASE
    elif st.session_state.tab == "database":
        st.markdown("## 🗄️ Database Schema")
        st.markdown("*Supabase (PostgreSQL) — production-ready structure.*")

        for table_name, cols in DB_TABLES.items():
            st.markdown(f"#### `{table_name}`")
            schema_lines = "\n".join(f'  <span class="tp">{c}</span>  <span class="kw">{t}</span>  <span class="cm">-- {n}</span>' for c, t, n in cols)
            st.markdown(f"""
            <div class="schema-block">
<span class="kw">CREATE TABLE</span> {table_name} (<br>
{schema_lines}<br>
);
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("### 🏗️ Tech architecture")
        st.markdown("""
        <div class="arch-row">
          <div class="arch-pill"><div class="arch-dot" style="background:#29B6F6"></div>React Native (mobile)</div>
          <div class="arch-pill"><div class="arch-dot" style="background:#F5B800"></div>Supabase (DB + Auth)</div>
          <div class="arch-pill"><div class="arch-dot" style="background:#E8704A"></div>Claude API (AI recs)</div>
          <div class="arch-pill"><div class="arch-dot" style="background:#66BB6A"></div>Mapbox (maps)</div>
          <div class="arch-pill"><div class="arch-dot" style="background:#AB47BC"></div>Cloudinary (photos)</div>
          <div class="arch-pill"><div class="arch-dot" style="background:#EC407A"></div>Expo Push (notifications)</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("### AI recommendation flow")
        flow = {
            "Step":   ["1 Input","2 Context","3 Scoring","4 Ranking","5 Output"],
            "What":   ["User mood, budget, vibe, group, extras","Time of day, location, weather, trending","Tag match, price filter, rating boost, social proof","Collaborative filtering + similarity","Top 3 picks + AI narrative explanation"],
            "Layer":  ["Frontend","Middleware","AI engine","ML model","API response"],
        }
        st.table(flow)

    # ════════════════════════════════════════════════════════════════ COMMUNITY
    elif st.session_state.tab == "community":
        st.markdown("## 🏆 Community & Gamification")

        st.markdown("### Badges")
        badges_html = '<div class="badge-grid">'
        for b in BADGES:
            badges_html += f"""
            <div class="badge-card">
              <div class="badge-icon">{b['icon']}</div>
              <div class="badge-name">{b['name']}</div>
              <div class="badge-desc">{b['desc']}</div>
            </div>"""
        badges_html += "</div>"
        st.markdown(badges_html, unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("### ✍️ Leave a review")
        with st.form("review_form"):
            rc1, rc2 = st.columns(2)
            with rc1:
                place_choice = st.selectbox("Place", [p["name"] for p in PLACES])
                rating_choice = st.slider("Rating", 1, 5, 5)
            with rc2:
                ambiance = st.slider("Ambiance", 1, 5, 4)
                price_fair = st.slider("Value for money", 1, 5, 4)
            review_text = st.text_area("Your experience", placeholder="Tell the community what you loved (or didn't)…")
            submit_r = st.form_submit_button("📤 Post review", use_container_width=True, type="primary")

        if submit_r and review_text:
            st.session_state.reviews.append({
                "place": place_choice, "rating": rating_choice,
                "ambiance": ambiance, "price_fair": price_fair,
                "text": review_text,
                "time": datetime.now().strftime("%d/%m/%Y %H:%M"),
            })
            st.success("✅ Review posted! You earned 10 XP 🎉")

        if st.session_state.reviews:
            st.markdown("### 📋 Community reviews")
            for r in reversed(st.session_state.reviews):
                st.markdown(f"""
                <div class="card">
                  <div style="display:flex;gap:.75rem;align-items:flex-start">
                    <div style="font-size:1.8rem">👤</div>
                    <div style="flex:1">
                      <div style="font-weight:700;font-size:.88rem">{r['place']}</div>
                      <div style="font-size:.72rem;color:var(--muted)">{r['time']}</div>
                      <div style="margin:.4rem 0;font-size:.8rem">
                        {'⭐'*r['rating']} &nbsp; Ambiance: {'⭐'*r['ambiance']} &nbsp; Value: {'⭐'*r['price_fair']}
                      </div>
                      <div style="font-size:.85rem;color:var(--text);line-height:1.55">{r['text']}</div>
                    </div>
                  </div>
                </div>
                """, unsafe_allow_html=True)

# ── Footer ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
  <strong style="font-family:'Playfair Display',serif;font-style:italic;font-size:1.1rem">Massilia</strong><br>
  <span style="font-size:.68rem;letter-spacing:2px;color:#aaa">PANIS · PASTIS · FOUGASSE</span><br><br>
  <em>"Pas fâché avec le plaisir"</em><br>
  <span style="font-size:.72rem">Built with ☀️ in Marseille · © 2025 Massilia</span>
</div>
""", unsafe_allow_html=True)
