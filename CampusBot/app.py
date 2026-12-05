import streamlit as st
from src.knowledge import load_knowledge_base, get_topic_count, SUGGESTIONS
from src.engine import find_answer
from css.style import apply_custom_css

# =========================================================
# CampusBot - Asisten Informasi Akademik Mahasiswa
# =========================================================

st.set_page_config(
    page_title="CampusBot | Asisten Mahasiswa",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

def start_new_chat():
    st.session_state.messages = []
    st.session_state.last_process = None
    st.session_state.chat_title = "Percakapan baru"

if "messages" not in st.session_state:
    st.session_state.messages = []
if "last_process" not in st.session_state:
    st.session_state.last_process = None
if "chat_title" not in st.session_state:
    st.session_state.chat_title = "Percakapan baru"
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False

# Muat Basis Pengetahuan dari data/knowledge_base.json
KNOWLEDGE_BASE = load_knowledge_base()
TOTAL_TOPICS = get_topic_count(KNOWLEDGE_BASE)

# ------------------------- SIDEBAR -------------------------
with st.sidebar:
    st.markdown("""
    <div class="brand">
        <div class="brand-icon">🎓</div>
        <div class="brand-name">CampusBot</div>
    </div>
    """, unsafe_allow_html=True)

    dark_mode = st.toggle("🌙 Mode Gelap (Biru Tua)", value=st.session_state.dark_mode)
    if dark_mode != st.session_state.dark_mode:
        st.session_state.dark_mode = dark_mode
        st.rerun()

    st.write("")

    if st.button("＋  Percakapan baru", use_container_width=True, type="primary"):
        start_new_chat()
        st.rerun()

    st.markdown("<div class='small-muted' style='margin:22px 0 10px'>RIWAYAT PERCAKAPAN</div>",
                unsafe_allow_html=True)

    if st.session_state.messages:
        first_user = next((m["content"] for m in st.session_state.messages if m["role"] == "user"), "Percakapan")
        st.caption(first_user[:35] + ("..." if len(first_user) > 35 else ""))
    else:
        st.caption("Belum ada percakapan.")

    st.divider()
    st.markdown("**Pengaturan Chatbot**")
    threshold = st.slider(
        "Batas kemiripan jawaban",
        min_value=0.10,
        max_value=0.90,
        value=0.25,
        step=0.05,
        help="Semakin tinggi nilainya, semakin mirip pertanyaan pengguna dengan contoh pertanyaan di basis pengetahuan."
    )
    st.caption(f"Threshold saat ini: **{threshold:.2f}**")

    if st.button("🔄 Reset percakapan", use_container_width=True):
        start_new_chat()
        st.rerun()

    st.divider()
    st.caption("CampusBot versi modular 2.0")
    st.caption("Basis pengetahuan: data/knowledge_base.json")

# Terapkan Tema CSS
apply_custom_css(st.session_state.dark_mode)

# ------------------------- MAIN UI -------------------------
st.markdown("""
<div class="hero">
    <div class="hero-icon">🎓</div>
    <h1>Hai, selamat datang di CampusBot!</h1>
    <p>Asisten virtual untuk membantu menjawab pertanyaan seputar kehidupan akademik mahasiswa.</p>
</div>
""", unsafe_allow_html=True)

metric1, metric2, metric3 = st.columns(3)
with metric1:
    st.markdown(f"<div class='info-card'><div class='info-label'>Topik tersedia</div><div class='info-value'>{TOTAL_TOPICS} Topik</div></div>", unsafe_allow_html=True)
with metric2:
    st.markdown("<div class='info-card'><div class='info-label'>Metode</div><div class='info-value'>Similarity</div></div>", unsafe_allow_html=True)
with metric3:
    st.markdown("<div class='info-card'><div class='info-label'>Mode</div><div class='info-value'>Offline JSON</div></div>", unsafe_allow_html=True)

st.write("")
left_col, right_col = st.columns([2.15, 1], gap="large")

with left_col:
    st.subheader("💬 Ruang Percakapan")

    if not st.session_state.messages:
        st.info("Mulai percakapan dengan memilih salah satu pertanyaan berikut atau ketik pertanyaanmu di bawah.")
        suggestion_cols = st.columns(2)
        for index, suggestion in enumerate(SUGGESTIONS):
            with suggestion_cols[index % 2]:
                if st.button(f"✨ {suggestion}", key=f"suggestion_{index}", use_container_width=True):
                    st.session_state.pending_question = suggestion
                    st.rerun()

    chat_container = st.container()
    with chat_container:
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

    prompt = st.chat_input("Tanyakan sesuatu tentang akademik kampus...")
    if "pending_question" in st.session_state:
        prompt = st.session_state.pop("pending_question")

    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})

        matched_item, score = find_answer(prompt, KNOWLEDGE_BASE, threshold)
        if matched_item:
            answer = matched_item["answer"]
            process = {
                "intent": matched_item["category"],
                "score": score,
                "status": "Pertanyaan cocok dengan basis pengetahuan."
            }
        else:
            answer = (
                "Maaf, saya belum menemukan jawaban yang sesuai dengan pertanyaan tersebut. "
                "Coba gunakan kata kunci seperti **KRS, KHS, IPK, jadwal kuliah, pembayaran, cuti akademik**, "
                "atau hubungi bagian akademik kampus untuk informasi resmi."
            )
            process = {
                "intent": "Belum dikenali",
                "score": score,
                "status": "Skor kemiripan belum mencapai batas yang ditentukan."
            }

        st.session_state.messages.append({"role": "assistant", "content": answer})
        st.session_state.last_process = process
        if st.session_state.chat_title == "Percakapan baru":
            st.session_state.chat_title = prompt[:35]
        st.rerun()

with right_col:
    st.subheader("🔎 Penjelasan Proses")
    if st.session_state.last_process:
        process = st.session_state.last_process
        st.markdown("**Intent terdeteksi**")
        st.success(process["intent"])
        st.markdown("**Confidence / skor kemiripan**")
        st.progress(min(process["score"], 1.0))
        st.metric("Skor", f"{process['score'] * 100:.1f}%")
        st.caption(process["status"])
        st.divider()
        st.markdown("**Cara kerja**")
        st.write("1. Pertanyaan diterima.")
        st.write("2. Teks dibandingkan dengan contoh pertanyaan di JSON.")
        st.write("3. Sistem memilih topik dengan skor tertinggi.")
        st.write("4. Jawaban ditampilkan jika skor melewati threshold.")
    else:
        st.info("Kirim pertanyaan untuk melihat intent, skor kemiripan, dan proses pemilihan jawaban.")
        st.markdown("**Topik yang tersedia**")
        for item in KNOWLEDGE_BASE:
            if item["category"].lower() != "salam":
                st.write(f"• {item['category']}")

st.markdown("<div class='footer'>CampusBot · Demo chatbot informasi akademik mahasiswa · Dibuat dengan Python & Streamlit</div>",
            unsafe_allow_html=True)
