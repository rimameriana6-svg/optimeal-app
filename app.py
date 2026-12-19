import streamlit as st
import pandas as pd
from datetime import date, datetime
import calendar
import re

# =========================================================
# KONFIGURASI HALAMAN
# =========================================================
st.set_page_config(
    page_title="OPTIMEAL",
    page_icon="🥗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# SESSION STATE
# =========================================================
if "page" not in st.session_state:
    st.session_state.page = "Beranda"

if "nama" not in st.session_state:
    st.session_state.nama = "Nama Mahasiswa"

if "nim" not in st.session_state:
    st.session_state.nim = "123456789"

if "ingredients" not in st.session_state:
    st.session_state.ingredients = [
        {"Nama": "Bayam", "Kategori": "Sayur", "Jumlah": "1 ikat", "Sisa Hari": 1},
        {"Nama": "Telur", "Kategori": "Protein", "Jumlah": "6 butir", "Sisa Hari": 7},
        {"Nama": "Tomat", "Kategori": "Sayur", "Jumlah": "3 buah", "Sisa Hari": 3},
    ]

if "expenses" not in st.session_state:
    st.session_state.expenses = []

if "budget" not in st.session_state:
    st.session_state.budget = 0

if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        {
            "role": "assistant",
            "content": "Halo! Ceritakan bahan makanan yang kamu punya, nanti aku bantu carikan menu masakan yang cocok. Contoh: “Saya punya telur, bayam, dan tomat.”"
        }
    ]

# =========================================================
# CSS TEMA SAGE & PUTIH
# =========================================================
st.markdown("""
<style>
    :root {
        --sage: #8A9A7B;
        --sage-dark: #65735A;
        --sage-light: #E8EDE3;
        --sage-soft: #F4F7F0;
        --cream: #FBFCF8;
        --ink: #263126;
        --muted: #6F786B;
        --white: #FFFFFF;
        --danger: #C96B5B;
        --warning: #D9A441;
    }

    .stApp {
        background:
            radial-gradient(circle at 92% 4%, rgba(138,154,123,0.14), transparent 26%),
            linear-gradient(180deg, #FBFCF8 0%, #F7F9F4 100%);
        color: var(--ink);
    }

    /* SIDEBAR */
    section[data-testid="stSidebar"] {
        background: #FFFFFF;
        border-right: 1px solid #E6ECE0;
    }

    section[data-testid="stSidebar"] > div {
        padding-top: 1.1rem;
    }

    .brand-wrap {
        padding: 0.35rem 0.2rem 1.1rem 0.2rem;
    }

    .brand-name {
        font-size: 1.55rem;
        font-weight: 800;
        letter-spacing: 0.08em;
        color: var(--sage-dark);
        line-height: 1;
    }

    .brand-tagline {
        font-size: 0.72rem;
        color: var(--muted);
        letter-spacing: 0.12em;
        text-transform: uppercase;
        margin-top: 0.35rem;
    }

    .brand-leaf {
        display: inline-block;
        width: 9px;
        height: 9px;
        border-radius: 50% 0 50% 50%;
        background: var(--sage);
        transform: rotate(-35deg);
        margin-right: 7px;
    }

    /* KARTU NAVIGASI */
    .nav-card {
        background: #FFFFFF;
        border: 1px solid #E8EDE3;
        border-radius: 18px;
        overflow: hidden;
        margin: 0.28rem 0 0.15rem 0;
        box-shadow: 0 8px 20px rgba(88, 104, 76, 0.06);
    }

    .nav-art {
        width: 100%;
        height: 82px;
        background: linear-gradient(135deg, #F4F7F0 0%, #E8EDE3 100%);
        display: flex;
        align-items: center;
        justify-content: center;
        overflow: hidden;
    }

    .nav-art svg {
        width: 100%;
        height: 82px;
        display: block;
    }

    .nav-copy {
        padding: 0.62rem 0.85rem 0.72rem 0.85rem;
    }

    .nav-copy b {
        display: block;
        font-size: 0.92rem;
        color: var(--ink);
        margin-bottom: 0.1rem;
    }

    .nav-copy span {
        display: block;
        font-size: 0.7rem;
        color: var(--muted);
        line-height: 1.3;
    }

    /* TOMBOL */
    .stButton > button {
        border-radius: 12px;
        border: 1px solid #DCE5D5;
        background: #FFFFFF;
        color: var(--sage-dark);
        font-weight: 650;
        transition: all 0.2s ease;
    }

    .stButton > button:hover {
        border-color: var(--sage);
        color: var(--sage-dark);
        background: var(--sage-soft);
    }

    .stButton > button[kind="primary"] {
        background: var(--sage);
        border-color: var(--sage);
        color: white;
    }

    .stButton > button[kind="primary"]:hover {
        background: var(--sage-dark);
        border-color: var(--sage-dark);
        color: white;
    }

    /* INPUT */
    .stTextInput input,
    .stNumberInput input,
    .stDateInput input,
    .stSelectbox div[data-baseweb="select"] > div,
    .stTextArea textarea {
        border-radius: 12px !important;
        border-color: #DDE6D7 !important;
        background: #FFFFFF !important;
    }

    div[data-testid="stForm"] {
        background: #FFFFFF;
        border: 1px solid #E8EDE3;
        padding: 1.15rem;
        border-radius: 18px;
        box-shadow: 0 10px 30px rgba(76, 92, 65, 0.05);
    }

    /* HERO */
    .hero {
        position: relative;
        overflow: hidden;
        background: linear-gradient(120deg, #FFFFFF 0%, #F1F5EC 100%);
        border: 1px solid #E5ECDF;
        border-radius: 26px;
        padding: 2.1rem 2.2rem;
        margin-bottom: 1.4rem;
        box-shadow: 0 18px 45px rgba(94, 110, 82, 0.08);
    }

    .hero:after {
        content: "";
        position: absolute;
        width: 240px;
        height: 240px;
        right: -70px;
        top: -95px;
        border-radius: 50%;
        background: rgba(138, 154, 123, 0.16);
    }

    .hero-kicker {
        font-size: 0.74rem;
        font-weight: 700;
        letter-spacing: 0.16em;
        text-transform: uppercase;
        color: var(--sage-dark);
        margin-bottom: 0.55rem;
    }

    .hero h1 {
        font-size: clamp(1.9rem, 4vw, 3.2rem);
        line-height: 1.05;
        letter-spacing: -0.04em;
        color: var(--ink);
        margin: 0 0 0.6rem 0;
    }

    .hero p {
        color: var(--muted);
        font-size: 0.98rem;
        max-width: 680px;
        margin-bottom: 0;
    }

    .identity-chip {
        display: inline-flex;
        gap: 0.7rem;
        align-items: center;
        margin-top: 1.25rem;
        background: #FFFFFF;
        border: 1px solid #E2E9DC;
        padding: 0.5rem 0.85rem 0.5rem 0.5rem;
        border-radius: 999px;
    }

    .identity-avatar {
        width: 39px;
        height: 39px;
        border-radius: 50%;
        display: grid;
        place-items: center;
        background: var(--sage);
        color: white;
        font-weight: 800;
        font-size: 0.9rem;
    }

    .identity-meta b {
        display: block;
        color: var(--ink);
        font-size: 0.85rem;
        line-height: 1.1;
    }

    .identity-meta span {
        color: var(--muted);
        font-size: 0.72rem;
    }

    /* SECTION TITLE */
    .section-head {
        margin: 1.1rem 0 0.75rem 0;
    }

    .section-head h2 {
        color: var(--ink);
        font-size: 1.45rem;
        letter-spacing: -0.025em;
        margin: 0;
    }

    .section-head p {
        color: var(--muted);
        font-size: 0.86rem;
        margin: 0.28rem 0 0 0;
    }

    /* CARD */
    .soft-card {
        background: #FFFFFF;
        border: 1px solid #E8EDE3;
        border-radius: 18px;
        padding: 1.1rem 1.2rem;
        box-shadow: 0 10px 28px rgba(76, 92, 65, 0.05);
        margin-bottom: 0.8rem;
    }

    .soft-card h3 {
        margin: 0 0 0.35rem 0;
        color: var(--ink);
        font-size: 1rem;
    }

    .soft-card p {
        color: var(--muted);
        margin: 0;
        font-size: 0.84rem;
        line-height: 1.55;
    }

    .badge {
        display: inline-block;
        border-radius: 999px;
        padding: 0.24rem 0.64rem;
        font-size: 0.72rem;
        font-weight: 700;
    }

    .badge-red { background: #FAE9E6; color: #A94F40; }
    .badge-orange { background: #FBF0DA; color: #A67522; }
    .badge-green { background: #EAF1E3; color: #5F7551; }

    .recipe-card {
        background: #FFFFFF;
        border: 1px solid #E4EBDD;
        border-left: 5px solid var(--sage);
        border-radius: 16px;
        padding: 1rem 1.15rem;
        margin-bottom: 0.65rem;
    }

    .recipe-card h4 {
        margin: 0 0 0.3rem 0;
        color: var(--ink);
        font-size: 1rem;
    }

    .recipe-card p {
        color: var(--muted);
        font-size: 0.84rem;
        line-height: 1.55;
        margin: 0.2rem 0;
    }

    .recipe-meta {
        font-size: 0.7rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: var(--sage-dark);
        font-weight: 700;
    }

    /* METRIK */
    div[data-testid="stMetric"] {
        background: #FFFFFF;
        border: 1px solid #E4EBDD;
        padding: 0.9rem 1rem;
        border-radius: 16px;
        box-shadow: 0 8px 22px rgba(76, 92, 65, 0.04);
    }

    div[data-testid="stMetricLabel"] {
        color: var(--muted);
    }

    div[data-testid="stMetricValue"] {
        color: var(--ink);
        font-weight: 800;
    }

    /* CHAT */
    div[data-testid="stChatMessage"] {
        background: #FFFFFF;
        border: 1px solid #E7EDE1;
        border-radius: 16px;
        padding: 0.7rem;
    }

    /* TABLE */
    div[data-testid="stDataFrame"] {
        border: 1px solid #E4EBDD;
        border-radius: 14px;
        overflow: hidden;
    }

    /* RESPONSIF */
    @media (max-width: 768px) {
        .hero {
            padding: 1.35rem 1.15rem;
            border-radius: 20px;
        }
        .hero h1 {
            font-size: 2rem;
        }
        .nav-art {
            height: 68px;
        }
        .nav-art svg {
            height: 68px;
        }
        section[data-testid="stSidebar"] {
            min-width: 290px;
        }
    }
</style>
""", unsafe_allow_html=True)

# =========================================================
# ILUSTRASI NAVIGASI
# =========================================================
NAV_ART = {
    "Beranda": """
    <svg viewBox="0 0 180 82" xmlns="http://www.w3.org/2000/svg">
        <rect x="0" y="0" width="180" height="82" fill="none"/>
        <circle cx="145" cy="17" r="20" fill="#DDE7D5"/>
        <path d="M42 55 L90 20 L138 55" fill="none" stroke="#718267" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M58 51 L58 68 L122 68 L122 51" fill="#FFFFFF" stroke="#718267" stroke-width="4" stroke-linejoin="round"/>
        <rect x="82" y="54" width="16" height="14" rx="4" fill="#A8B79A"/>
        <path d="M137 38 C151 25 164 29 166 30 C164 45 151 50 137 38Z" fill="#9CAD8E"/>
        <path d="M139 40 C147 38 155 34 162 31" fill="none" stroke="#65755A" stroke-width="2" stroke-linecap="round"/>
    </svg>
    """,
    "Bahan Makanan": """
    <svg viewBox="0 0 180 82" xmlns="http://www.w3.org/2000/svg">
        <rect x="0" y="0" width="180" height="82" fill="none"/>
        <circle cx="36" cy="21" r="16" fill="#DDE7D5"/>
        <path d="M50 43 C50 62 72 70 90 70 C108 70 130 62 130 43Z" fill="#FFFFFF" stroke="#718267" stroke-width="4" stroke-linejoin="round"/>
        <path d="M50 43 C67 51 113 51 130 43" fill="none" stroke="#718267" stroke-width="4"/>
        <path d="M72 42 C65 28 72 17 83 14 C91 24 87 36 80 43" fill="#9CAD8E"/>
        <path d="M91 41 C90 25 98 15 108 14 C116 25 108 37 99 43" fill="#B8C6AC"/>
        <circle cx="103" cy="41" r="8" fill="#D8B77A"/>
        <path d="M70 38 C84 34 101 34 115 39" fill="none" stroke="#65755A" stroke-width="2" stroke-linecap="round"/>
    </svg>
    """,
    "Tanya AI": """
    <svg viewBox="0 0 180 82" xmlns="http://www.w3.org/2000/svg">
        <rect x="0" y="0" width="180" height="82" fill="none"/>
        <circle cx="147" cy="22" r="19" fill="#DDE7D5"/>
        <rect x="40" y="18" width="96" height="43" rx="15" fill="#FFFFFF" stroke="#718267" stroke-width="4"/>
        <path d="M58 61 L54 72 L70 61" fill="#FFFFFF" stroke="#718267" stroke-width="4" stroke-linejoin="round"/>
        <circle cx="68" cy="40" r="4" fill="#9CAD8E"/>
        <circle cx="88" cy="40" r="4" fill="#9CAD8E"/>
        <circle cx="108" cy="40" r="4" fill="#9CAD8E"/>
        <path d="M141 35 L144 43 L152 46 L144 49 L141 57 L138 49 L130 46 L138 43Z" fill="#B7C6AA"/>
        <path d="M35 27 L37 32 L42 34 L37 36 L35 41 L33 36 L28 34 L33 32Z" fill="#D2DDCA"/>
    </svg>
    """,
    "Keuangan": """
    <svg viewBox="0 0 180 82" xmlns="http://www.w3.org/2000/svg">
        <rect x="0" y="0" width="180" height="82" fill="none"/>
        <circle cx="146" cy="21" r="18" fill="#DDE7D5"/>
        <rect x="39" y="25" width="100" height="39" rx="11" fill="#9CAD8E" stroke="#718267" stroke-width="4"/>
        <path d="M39 38 L139 38" stroke="#718267" stroke-width="3"/>
        <rect x="103" y="42" width="36" height="13" rx="6" fill="#FFFFFF" stroke="#718267" stroke-width="3"/>
        <circle cx="123" cy="48.5" r="3" fill="#718267"/>
        <circle cx="152" cy="52" r="13" fill="#E9D6A9" stroke="#B59A5F" stroke-width="3"/>
        <path d="M147 52 C150 50 152 50 155 52 C152 55 149 55 147 52Z" fill="#B59A5F"/>
        <path d="M52 26 C45 14 55 9 62 10 C66 19 62 24 55 27" fill="#B8C6AC"/>
    </svg>
    """
}

# =========================================================
# DATA RESEP LOKAL
# =========================================================
RECIPES = [
    {
        "nama": "Tumis Bayam Bawang Putih",
        "bahan": ["bayam", "bawang putih", "bawang merah", "cabai"],
        "waktu": "10 menit",
        "tag": "Sarapan, Sayur, Cepat",
        "langkah": "Tumis bawang hingga harum, masukkan bayam, tambahkan sedikit garam, lalu masak sebentar agar tetap hijau."
    },
    {
        "nama": "Omelet Sayur",
        "bahan": ["telur", "bayam", "tomat", "bawang bombay"],
        "waktu": "12 menit",
        "tag": "Sarapan, Protein",
        "langkah": "Kocok telur, campurkan sayuran cincang, lalu masak di teflon dengan sedikit minyak hingga matang."
    },
    {
        "nama": "Sup Tomat Telur",
        "bahan": ["tomat", "telur", "bawang putih", "daun bawang"],
        "waktu": "15 menit",
        "tag": "Berkuah, Hemat",
        "langkah": "Tumis bawang dan tomat, tambahkan air, didihkan, lalu masukkan telur yang telah dikocok sambil diaduk."
    },
    {
        "nama": "Nasi Goreng Sayur",
        "bahan": ["nasi", "telur", "wortel", "bawang putih", "kecap"],
        "waktu": "15 menit",
        "tag": "Makan Utama, Hemat",
        "langkah": "Tumis bawang, masukkan telur dan sayuran, lalu tambahkan nasi dan kecap. Masak hingga rata."
    },
    {
        "nama": "Capcay Sederhana",
        "bahan": ["wortel", "kol", "brokoli", "bawang putih", "saus tiram"],
        "waktu": "18 menit",
        "tag": "Sayur, Makan Utama",
        "langkah": "Tumis bawang putih, masukkan sayuran keras terlebih dahulu, lalu tambahkan saus tiram dan sedikit air."
    },
    {
        "nama": "Perkedel Kentang",
        "bahan": ["kentang", "telur", "daun bawang", "bawang putih"],
        "waktu": "25 menit",
        "tag": "Lauk, Protein",
        "langkah": "Haluskan kentang rebus, campur bumbu dan daun bawang, bentuk bulat, celup telur, lalu goreng."
    },
    {
        "nama": "Ayam Kecap Mentega",
        "bahan": ["ayam", "kecap", "bawang bombay", "mentega"],
        "waktu": "30 menit",
        "tag": "Protein, Makan Utama",
        "langkah": "Tumis bawang bombay dengan mentega, masukkan ayam, tambahkan kecap dan air, lalu masak hingga meresap."
    },
    {
        "nama": "Pisang Goreng Crispy",
        "bahan": ["pisang", "tepung", "gula", "air"],
        "waktu": "15 menit",
        "tag": "Camilan, Hemat",
        "langkah": "Campur tepung dan air, celupkan pisang, lalu goreng hingga keemasan."
    },
    {
        "nama": "Salad Tomat Mentimun",
        "bahan": ["tomat", "mentimun", "selada", "jeruk nipis"],
        "waktu": "8 menit",
        "tag": "Sehat, Tanpa Masak",
        "langkah": "Potong semua bahan, beri perasan jeruk nipis dan sedikit garam, lalu aduk rata."
    },
    {
        "nama": "Tahu Tempe Bacem",
        "bahan": ["tahu", "tempe", "kecap", "bawang putih", "gula merah"],
        "waktu": "30 menit",
        "tag": "Protein, Hemat",
        "langkah": "Rebus tahu dan tempe dengan bumbu, lalu goreng sebentar sebelum disajikan."
    },
    {
        "nama": "Sop Ayam Sayur",
        "bahan": ["ayam", "wortel", "kentang", "bawang putih", "seledri"],
        "waktu": "35 menit",
        "tag": "Berkuah, Protein",
        "langkah": "Rebus ayam hingga empuk, masukkan sayuran dan bumbu, lalu masak hingga semua bahan matang."
    },
    {
        "nama": "Pancake Pisang Oat",
        "bahan": ["pisang", "oat", "telur", "susu"],
        "waktu": "15 menit",
        "tag": "Sarapan, Sehat",
        "langkah": "Haluskan pisang, campur dengan oat, telur, dan susu, lalu panggang di teflon hingga kecokelatan."
    }
]

KNOWN_INGREDIENTS = sorted(
    {
        bahan
        for resep in RECIPES
        for bahan in resep["bahan"]
    }
)

# =========================================================
# FUNGSI BANTU
# =========================================================
def format_rupiah(nilai):
    try:
        return f"Rp {int(nilai):,}".replace(",", ".")
    except Exception:
        return "Rp 0"


def nav_card(title, subtitle):
    st.markdown(
        f"""
        <div class="nav-card">
            <div class="nav-art">{NAV_ART[title]}</div>
            <div class="nav-copy">
                <b>{title}</b>
                <span>{subtitle}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def set_page(page_name):
    st.session_state.page = page_name
    st.rerun()


def urgency_label(days):
    if days <= 1:
        return "Hari ini", "badge-red"
    elif days <= 3:
        return "Segera", "badge-orange"
    elif days <= 7:
        return "Minggu ini", "badge-green"
    return "Masih aman", "badge-green"


def get_ingredient_names():
    return [item["Nama"].lower().strip() for item in st.session_state.ingredients]


def local_ai_reply(pesan):
    teks = pesan.lower()
    found = []

    for bahan in KNOWN_INGREDIENTS:
        if re.search(r"\b" + re.escape(bahan) + r"\b", teks):
            found.append(bahan)

    if not found:
        kandidat = re.split(r",| dan | serta | dengan ", teks)
        for item in kandidat:
            item = item.strip(" .!?")
            if item and len(item) <= 30:
                found.append(item)

    found = list(dict.fromkeys(found))

    if any(kata in teks for kata in ["hemat", "murah", "budget"]):
        return (
            "Untuk menu hemat, prioritaskan bahan yang sudah ada di rumah, "
            "pilih protein nabati seperti tahu dan tempe, serta olah sayuran menjadi tumis atau sup. "
            "Menu seperti Tumis Bayam Bawang Putih, Nasi Goreng Sayur, dan Tahu Tempe Bacem "
            "relatif murah dan cepat dibuat."
        )

    if any(kata in teks for kata in ["sarapan", "pagi"]):
        rekomendasi = [r for r in RECIPES if "Sarapan" in r["tag"]]
    elif any(kata in teks for kata in ["protein", "otot"]):
        rekomendasi = [r for r in RECIPES if "Protein" in r["tag"]]
    elif any(kata in teks for kata in ["sayur", "sehat", "diet"]):
        rekomendasi = [r for r in RECIPES if "Sayur" in r["tag"] or "Sehat" in r["tag"]]
    else:
        skor_resep = []
        for resep in RECIPES:
            irisan = set(found) & set(resep["bahan"])
            skor = len(irisan)
            if skor > 0:
                skor_resep.append((skor, len(resep["bahan"]), resep, irisan))

        skor_resep.sort(key=lambda x: (-x[0], x[1]))
        rekomendasi = [item[2] for item in skor_resep[:3]]

    if not rekomendasi:
        return (
            "Aku belum menemukan bahan yang cukup spesifik. Coba tulis bahan utama yang kamu punya, "
            "misalnya: “telur, bayam, tomat” atau “nasi, wortel, ayam”. "
            "Aku akan mencarikan menu yang paling cocok dari daftar resep lokal."
        )

    bahan_dikenal = ", ".join(found) if found else "bahan yang kamu sebutkan"
    balasan = f"Berdasarkan bahan **{bahan_dikenal}**, menu yang bisa kamu coba:\n\n"

    for resep in rekomendasi[:3]:
        balasan += (
            f"**{resep['nama']}**  \n"
            f"Waktu: {resep['waktu']} · Tag: {resep['tag']}  \n"
            f"Bahan utama: {', '.join(resep['bahan'])}.  \n"
            f"Cara singkat: {resep['langkah']}\n\n"
        )

    balasan += (
        "Tips: dahulukan bahan dengan sisa umur paling pendek. "
        "Kamu bisa mengecek prioritasnya di menu **Bahan Makanan**."
    )
    return balasan


def finance_advice(budget, total_spent, df):
    saran = []

    if budget <= 0:
        return [
            "Masukkan nominal anggaran bulanan terlebih dahulu agar aku bisa menghitung kondisi keuanganmu.",
            "Setelah anggaran diisi, catat pengeluaran per kategori supaya analisisnya lebih akurat."
        ]

    remaining = budget - total_spent
    percentage = (total_spent / budget) * 100 if budget > 0 else 0

    if percentage >= 100:
        saran.append(
            f"Pengeluaranmu sudah melewati anggaran sebesar {format_rupiah(abs(remaining))}. "
            "Hentikan pengeluaran non-esensial sampai akhir bulan."
        )
    elif percentage >= 80:
        saran.append(
            f"Kamu sudah memakai {percentage:.0f}% anggaran. Sisa {format_rupiah(remaining)} "
            "sebaiknya hanya dipakai untuk kebutuhan pokok."
        )
    elif percentage >= 50:
        saran.append(
            f"Pemakaian anggaran masih terkendali di {percentage:.0f}%. "
            f"Sisa {format_rupiah(remaining)} bisa dibagi untuk kebutuhan hingga akhir bulan."
        )
    else:
        saran.append(
            f"Kondisi keuangan masih sehat karena baru memakai {percentage:.0f}% anggaran. "
            f"Kamu masih memiliki {format_rupiah(remaining)}."
        )

    if not df.empty:
        kategori = df.groupby("Kategori")["Nominal"].sum().sort_values(ascending=False)
        teratas = kategori.index[0]
        nilai_teratas = kategori.iloc[0]
        porsi = (nilai_teratas / total_spent) * 100 if total_spent > 0 else 0

        saran.append(
            f"Kategori terbesar adalah **{teratas}** dengan total {format_rupiah(nilai_teratas)} "
            f"atau sekitar {porsi:.0f}% dari pengeluaran."
        )

        if teratas == "Makanan & Minuman" and porsi > 35:
            saran.append(
                "Porsi makan masih cukup besar. Coba masak dari bahan yang sudah ada, "
                "bawa bekal, dan kurangi pembelian minuman kemasan."
            )
        elif teratas == "Hiburan" and porsi > 20:
            saran.append(
                "Pengeluaran hiburan cukup dominan. Tetapkan batas bulanan dan pilih hiburan "
                "yang biayanya tetap atau gratis."
            )
        elif teratas == "Belanja" and porsi > 30:
            saran.append(
                "Belanja konsumtif perlu dikendalikan. Gunakan daftar belanja dan tunggu 24 jam "
                "sebelum membeli barang non-kebutuhan."
            )

        tabungan = kategori.get("Tabungan", 0)
        if tabungan <= 0:
            saran.append(
                "Belum ada catatan tabungan. Sisihkan minimal 10% dari anggaran di awal bulan, "
                "bukan dari sisa pengeluaran."
            )
        else:
            rasio_tabungan = (tabungan / budget) * 100
            saran.append(
                f"Tabunganmu saat ini sekitar {rasio_tabungan:.0f}% dari anggaran. "
                "Target minimal yang sehat adalah 20%."
            )

    today = date.today()
    last_day = calendar.monthrange(today.year, today.month)[1]
    days_left = max(last_day - today.day + 1, 1)
    safe_daily = max(remaining, 0) / days_left

    saran.append(
        f"Agar aman sampai akhir bulan, batas belanja harianmu sekitar {format_rupiah(safe_daily)} "
        f"untuk {days_left} hari tersisa."
    )

    saran.append(
        "Gunakan pola 50/30/20: 50% kebutuhan, 30% keinginan, dan 20% tabungan. "
        "Sesuaikan persentase dengan kondisimu, tetapi usahakan tabungan tetap disisihkan."
    )

    return saran


# =========================================================
# SIDEBAR & NAVIGASI
# =========================================================
with st.sidebar:
    st.markdown(
        """
        <div class="brand-wrap">
            <div class="brand-name"><span class="brand-leaf"></span>OPTIMEAL</div>
            <div class="brand-tagline">Olahan bijak · Hidup hemat</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    nav_items = [
        ("Beranda", "Identitas & ringkasan aplikasi"),
        ("Bahan Makanan", "Prioritas bahan yang harus diolah"),
        ("Tanya AI", "Rekomendasi menu dari bahanmu"),
        ("Keuangan", "Anggaran, pengeluaran & saran hemat"),
    ]

    for title, subtitle in nav_items:
        nav_card(title, subtitle)
        is_active = st.session_state.page == title
        if st.button(
            f"Buka {title}",
            key=f"nav_{title}",
            use_container_width=True,
            type="primary" if is_active else "secondary"
        ):
            set_page(title)

    st.markdown(
        f"""
        <div style="margin-top:1.2rem;padding:0.85rem;border-radius:14px;
                    background:#F4F7F0;border:1px solid #E4EBDD;
                    color:#65735A;font-size:0.74rem;line-height:1.45;">
            <b style="color:#46523F;">Tanpa API key</b><br>
            Asisten menu berjalan lokal dengan pencocokan bahan dan aturan resep.
        </div>
        """,
        unsafe_allow_html=True
    )

page = st.session_state.page

# =========================================================
# HALAMAN BERANDA
# =========================================================
if page == "Beranda":
    inisial = "".join([kata[0].upper() for kata in st.session_state.nama.split()[:2]]) or "O"

    st.markdown(
        f"""
        <div class="hero">
            <div class="hero-kicker">Smart kitchen & personal finance</div>
            <h1>Masak lebih cerdas,<br>belanja lebih bijak.</h1>
            <p>
                OPTIMEAL membantumu menentukan bahan yang harus segera diolah,
                menemukan menu dari bahan yang tersedia, dan menjaga pengeluaran tetap terkendali.
            </p>
            <div class="identity-chip">
                <div class="identity-avatar">{inisial}</div>
                <div class="identity-meta">
                    <b>{st.session_state.nama}</b>
                    <span>NIM {st.session_state.nim}</span>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    col_a, col_b = st.columns([1.1, 1])

    with col_a:
        st.markdown(
            """
            <div class="section-head">
                <h2>Identitas pengguna</h2>
                <p>Nama dan NIM dapat diubah kapan saja.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        with st.form("form_identitas"):
            nama = st.text_input("Nama lengkap", value=st.session_state.nama)
            nim = st.text_input("NIM", value=st.session_state.nim)
            simpan = st.form_submit_button("Simpan identitas", use_container_width=True, type="primary")

            if simpan:
                if nama.strip() == "" or nim.strip() == "":
                    st.error("Nama dan NIM tidak boleh kosong.")
                else:
                    st.session_state.nama = nama.strip()
                    st.session_state.nim = nim.strip()
                    st.success("Identitas berhasil diperbarui.")
                    st.rerun()

    with col_b:
        st.markdown(
            """
            <div class="section-head">
                <h2>Ringkasan hari ini</h2>
                <p>Tiga hal yang bisa langsung kamu lakukan.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        prioritas = sorted(st.session_state.ingredients, key=lambda x: x["Sisa Hari"])
        bahan_prioritas = prioritas[0]["Nama"] if prioritas else "Belum ada bahan"

        st.markdown(
            f"""
            <div class="soft-card">
                <h3>01 · Olah yang paling cepat rusak</h3>
                <p>Prioritas saat ini: <b>{bahan_prioritas}</b>. Buka menu Bahan Makanan
                untuk melihat seluruh daftar berdasarkan sisa umur simpan.</p>
            </div>
            <div class="soft-card">
                <h3>02 · Tanya menu dari bahanmu</h3>
                <p>Tulis bahan yang tersedia di menu Tanya AI. Asisten lokal akan
                mencocokkannya dengan resep tanpa memerlukan API key.</p>
            </div>
            <div class="soft-card">
                <h3>03 · Catat pengeluaran</h3>
                <p>Masukkan anggaran bulanan dan catat pengeluaran agar kamu mendapat
                saran hemat yang sesuai kondisi keuangan.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

# =========================================================
# HALAMAN BAHAN MAKANAN
# =========================================================
elif page == "Bahan Makanan":
    st.markdown(
        """
        <div class="section-head">
            <h2>Bahan Makanan</h2>
            <p>Dahulukan bahan dengan sisa umur simpan paling pendek agar tidak terbuang.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    with st.form("form_bahan"):
        c1, c2, c3, c4 = st.columns([1.4, 1, 1, 1])

        with c1:
            nama_bahan = st.text_input("Nama bahan", placeholder="Contoh: bayam")
        with c2:
            kategori = st.selectbox(
                "Kategori",
                ["Sayur", "Buah", "Protein", "Karbohidrat", "Dairy", "Bumbu", "Lainnya"]
            )
        with c3:
            jumlah = st.text_input("Jumlah", placeholder="Contoh: 1 ikat")
        with c4:
            sisa_hari = st.number_input("Sisa hari", min_value=0, max_value=365, value=3)

        tambah = st.form_submit_button("Tambahkan bahan", use_container_width=True, type="primary")

        if tambah:
            if nama_bahan.strip() == "":
                st.error("Nama bahan wajib diisi.")
            else:
                st.session_state.ingredients.append(
                    {
                        "Nama": nama_bahan.strip().title(),
                        "Kategori": kategori,
                        "Jumlah": jumlah.strip() if jumlah.strip() else "-",
                        "Sisa Hari": int(sisa_hari)
                    }
                )
                st.success(f"{nama_bahan.strip().title()} berhasil ditambahkan.")
                st.rerun()

    if not st.session_state.ingredients:
        st.info("Belum ada bahan. Tambahkan bahan pertamamu di atas.")
    else:
        data_bahan = sorted(
            st.session_state.ingredients,
            key=lambda x: (x["Sisa Hari"], x["Nama"])
        )

        prioritas_hari_ini = sum(1 for item in data_bahan if item["Sisa Hari"] <= 1)
        segera = sum(1 for item in data_bahan if 2 <= item["Sisa Hari"] <= 3)

        m1, m2, m3 = st.columns(3)
        m1.metric("Total bahan", len(data_bahan))
        m2.metric("Harus diolah hari ini", prioritas_hari_ini)
        m3.metric("Segera diolah", segera)

        st.markdown("### Urutan prioritas")

        for item in data_bahan:
            label, badge_class = urgency_label(item["Sisa Hari"])
            sisa_text = "hari ini" if item["Sisa Hari"] <= 0 else f"{item['Sisa Hari']} hari lagi"

            st.markdown(
                f"""
                <div class="soft-card">
                    <div style="display:flex;justify-content:space-between;gap:1rem;align-items:flex-start;">
                        <div>
                            <h3>{item['Nama']}</h3>
                            <p>{item['Kategori']} · {item['Jumlah']} · sisa {sisa_text}</p>
                        </div>
                        <span class="badge {badge_class}">{label}</span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

        df_bahan = pd.DataFrame(data_bahan)
        st.markdown("### Tabel bahan")
        st.dataframe(
            df_bahan.rename(columns={"Sisa Hari": "Sisa Hari"}),
            use_container_width=True,
            hide_index=True
        )

        with st.expander("Hapus bahan"):
            pilihan_hapus = st.selectbox(
                "Pilih bahan yang sudah diolah atau ingin dihapus",
                [item["Nama"] for item in st.session_state.ingredients],
                key="hapus_bahan_select"
            )

            if st.button("Hapus bahan terpilih", use_container_width=True):
                st.session_state.ingredients = [
                    item for item in st.session_state.ingredients
                    if item["Nama"] != pilihan_hapus
                ]
                st.success(f"{pilihan_hapus} dihapus dari daftar.")
                st.rerun()

        st.markdown(
            """
            <div class="soft-card" style="margin-top:1rem;">
                <h3>Tips mengurangi food waste</h3>
                <p>
                    Olah bahan berumur pendek menjadi menu campuran seperti tumis, sup, atau omelet.
                    Simpan sayuran dalam wadah tertutup dan pisahkan buah yang sudah terlalu matang.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

# =========================================================
# HALAMAN TANYA AI
# =========================================================
elif page == "Tanya AI":
    st.markdown(
        """
        <div class="section-head">
            <h2>Tanya AI</h2>
            <p>Asisten lokal tanpa API key. Sebutkan bahan yang kamu punya, lalu dapatkan rekomendasi menu.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="soft-card">
            <h3>Contoh pertanyaan</h3>
            <p>
                “Saya punya telur, bayam, dan tomat, menu apa yang cocok?” ·
                “Buatkan menu sarapan dari pisang dan oat.” ·
                “Rekomendasi masakan hemat dari tahu dan tempe.”
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    for chat in st.session_state.chat_history:
        with st.chat_message(chat["role"]):
            st.markdown(chat["content"])

    user_input = st.chat_input("Tulis bahan atau pertanyaanmu di sini...")

    if user_input:
        st.session_state.chat_history.append(
            {"role": "user", "content": user_input}
        )
        balasan = local_ai_reply(user_input)
        st.session_state.chat_history.append(
            {"role": "assistant", "content": balasan}
        )
        st.rerun()

    if st.button("Hapus riwayat percakapan", use_container_width=False):
        st.session_state.chat_history = [
            {
                "role": "assistant",
                "content": "Riwayat dibersihkan. Ceritakan bahan makanan yang kamu punya."
            }
        ]
        st.rerun()

# =========================================================
# HALAMAN KEUANGAN
# =========================================================
elif page == "Keuangan":
    st.markdown(
        """
        <div class="section-head">
            <h2>Keuangan</h2>
            <p>Catat anggaran dan pengeluaran, lalu dapatkan saran hemat otomatis.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    col_budget, col_tips = st.columns([1, 1.35])

    with col_budget:
        with st.form("form_budget"):
            budget_baru = st.number_input(
                "Anggaran bulanan (Rp)",
                min_value=0,
                step=50000,
                value=int(st.session_state.budget),
                format="%d"
            )

            simpan_budget = st.form_submit_button(
                "Simpan anggaran",
                use_container_width=True,
                type="primary"
            )

            if simpan_budget:
                st.session_state.budget = int(budget_baru)
                st.success("Anggaran bulanan disimpan.")
                st.rerun()

    with col_tips:
        st.markdown(
            """
            <div class="soft-card">
                <h3>Prinsip 50/30/20</h3>
                <p>
                    50% untuk kebutuhan pokok, 30% untuk keinginan, dan 20% untuk tabungan.
                    Persentase ini panduan awal, bukan aturan kaku. Yang terpenting adalah
                    pengeluaran tidak melebihi anggaran dan tabungan tetap disisihkan.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with st.form("form_pengeluaran"):
        st.markdown("### Catat pengeluaran")

        e1, e2, e3 = st.columns([1, 1, 1.2])

        with e1:
            tanggal = st.date_input("Tanggal", value=date.today())
        with e2:
            kategori_pengeluaran = st.selectbox(
                "Kategori",
                [
                    "Makanan & Minuman",
                    "Transportasi",
                    "Belanja",
                    "Tagihan",
                    "Hiburan",
                    "Kesehatan",
                    "Pendidikan",
                    "Tabungan",
                    "Lainnya"
                ]
            )
        with e3:
            nominal = st.number_input(
                "Nominal (Rp)",
                min_value=0,
                step=5000,
                value=0,
                format="%d"
            )

        catatan = st.text_input("Catatan", placeholder="Contoh: makan siang kampus")

        simpan_pengeluaran = st.form_submit_button(
            "Tambahkan pengeluaran",
            use_container_width=True,
            type="primary"
        )

        if simpan_pengeluaran:
            if nominal <= 0:
                st.error("Nominal pengeluaran harus lebih dari nol.")
            else:
                st.session_state.expenses.append(
                    {
                        "Tanggal": tanggal,
                        "Kategori": kategori_pengeluaran,
                        "Catatan": catatan.strip() if catatan.strip() else "-",
                        "Nominal": int(nominal)
                    }
                )
                st.success("Pengeluaran berhasil dicatat.")
                st.rerun()

    if st.session_state.expenses:
        df = pd.DataFrame(st.session_state.expenses)
        total_spent = int(df["Nominal"].sum())
        budget = int(st.session_state.budget)
        remaining = budget - total_spent
        percentage = (total_spent / budget * 100) if budget > 0 else 0

        st.markdown("### Ringkasan keuangan")

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Anggaran", format_rupiah(budget))
        m2.metric("Total pengeluaran", format_rupiah(total_spent))
        m3.metric("Sisa anggaran", format_rupiah(remaining))
        m4.metric("Terpakai", f"{percentage:.0f}%")

        if budget > 0:
            st.progress(min(percentage / 100, 1.0))
            if percentage >= 100:
                st.error("Anggaran sudah terlampaui.")
            elif percentage >= 80:
                st.warning("Anggaran hampir habis. Prioritaskan kebutuhan pokok.")
            else:
                st.success("Pengeluaran masih dalam batas anggaran.")

        st.markdown("### Pengeluaran per kategori")

        kategori_df = (
            df.groupby("Kategori", as_index=False)["Nominal"]
            .sum()
            .sort_values("Nominal", ascending=False)
        )

        st.bar_chart(
            kategori_df.set_index("Kategori")["Nominal"],
            use_container_width=True
        )

        st.markdown("### Riwayat pengeluaran")

        tampilan = df.copy()
        tampilan["Tanggal"] = pd.to_datetime(tampilan["Tanggal"]).dt.strftime("%d-%m-%Y")
        tampilan["Nominal"] = tampilan["Nominal"].apply(format_rupiah)

        st.dataframe(
            tampilan[["Tanggal", "Kategori", "Catatan", "Nominal"]],
            use_container_width=True,
            hide_index=True
        )

        with st.expander("Hapus catatan pengeluaran"):
            opsi = [
                f"{i + 1}. {row['Tanggal']} · {row['Kategori']} · {format_rupiah(row['Nominal'])}"
                for i, row in df.iterrows()
            ]

            pilihan = st.selectbox("Pilih catatan", opsi)

            if st.button("Hapus catatan terpilih", use_container_width=True):
                index_hapus = opsi.index(pilihan)
                st.session_state.expenses.pop(index_hapus)
                st.success("Catatan pengeluaran dihapus.")
                st.rerun()

        st.markdown("### Saran hemat dari OPTIMEAL")

        for saran in finance_advice(budget, total_spent, df):
            st.markdown(
                f"""
                <div class="soft-card">
                    <p>{saran}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

    else:
        st.info(
            "Belum ada pengeluaran yang dicatat. Setelah menambahkan catatan, "
            "ringkasan dan saran hemat akan muncul di sini."
        )

# =========================================================
# FOOTER
# =========================================================
st.markdown(
    """
    <div style="text-align:center;color:#8A9485;font-size:0.72rem;
                padding:2rem 0 1rem 0;letter-spacing:0.04em;">
        OPTIMEAL · Olahan bijak, hidup hemat · Dibuat dengan Streamlit
    </div>
    """,
    unsafe_allow_html=True
)