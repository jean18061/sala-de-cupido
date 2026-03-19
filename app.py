import streamlit as st
from supabase import create_client
from datetime import datetime
import pytz

# ── Credenciales ──
SUPABASE_URL = "https://ulrqmkaapwjtbgxhfgyh.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InVscnFta2FhcHdqdGJneGhmZ3loIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzM5NTMwNzAsImV4cCI6MjA4OTUyOTA3MH0.o5CpW0Eun-TFimP40ewdEnEM_yOp32UekW3bZxMx3OI"

sb = create_client(SUPABASE_URL, SUPABASE_KEY)

# ── Config página ──
st.set_page_config(
    page_title="🫶 Sala de Cupido",
    page_icon="🫶",
    layout="centered"
)

# ── Estilos ──
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;1,400&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

/* ── Fondo ── */
.stApp {
    background: linear-gradient(135deg, #fff0f5 0%, #fff7f0 50%, #fdf2f8 100%);
}

/* ── Quitar padding lateral excesivo en móvil ── */
.block-container {
    padding-left: 1rem !important;
    padding-right: 1rem !important;
    padding-top: 1rem !important;
    max-width: 100% !important;
}

/* ── Header ── */
.cupido-header {
    text-align: center;
    padding: 1rem 0.5rem 0.5rem;
}
.cupido-title {
    font-family: 'Playfair Display', serif;
    font-size: clamp(1.4rem, 6vw, 2.2rem);
    color: #e11d48;
    line-height: 1.2;
    margin: 0;
}
.cupido-sub {
    color: #9f1239;
    font-size: clamp(0.78rem, 3vw, 0.95rem);
    margin-top: 0.3rem;
    letter-spacing: 0.5px;
}

/* ── Registro card ── */
.reg-card {
    background: rgba(255,255,255,0.88);
    border: 1.5px solid #fda4af44;
    border-radius: 14px;
    padding: 0.9rem 1rem;
    margin-bottom: 0.6rem;
    box-shadow: 0 3px 14px rgba(225,29,72,0.07);
    word-break: break-word;
}
.reg-card.concluida {
    background: linear-gradient(135deg, #f0fdf4, #dcfce7);
    border-color: #86efac88;
}
.reg-nombre {
    font-family: 'Playfair Display', serif;
    font-size: clamp(1rem, 4vw, 1.15rem);
    font-weight: 700;
    color: #1a0a0e;
}
.reg-detalle {
    color: #6b3a4a;
    font-size: clamp(0.82rem, 3.5vw, 0.9rem);
    margin-top: 0.25rem;
    line-height: 1.5;
}
.reg-fecha {
    color: #be85a0;
    font-size: clamp(0.72rem, 2.8vw, 0.78rem);
    margin-top: 0.3rem;
}
.badge-proceso {
    display: inline-block;
    background: #fff3cd;
    color: #92400e;
    border-radius: 50px;
    padding: 0.2rem 0.75rem;
    font-size: clamp(0.72rem, 2.8vw, 0.8rem);
    font-weight: 700;
}
.badge-concluida {
    display: inline-block;
    background: #d1fae5;
    color: #065f46;
    border-radius: 50px;
    padding: 0.2rem 0.75rem;
    font-size: clamp(0.72rem, 2.8vw, 0.8rem);
    font-weight: 700;
}

/* ── Botones Streamlit ── */
.stButton > button {
    border-radius: 12px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 600 !important;
    font-size: clamp(0.82rem, 3.5vw, 0.95rem) !important;
    width: 100% !important;
    padding: 0.55rem 0.5rem !important;
    transition: all 0.2s !important;
}

/* ── Métricas más compactas en móvil ── */
[data-testid="metric-container"] {
    background: rgba(255,255,255,0.7);
    border: 1px solid #fda4af44;
    border-radius: 12px;
    padding: 0.5rem !important;
    text-align: center;
}
[data-testid="stMetricValue"] {
    font-size: clamp(1.2rem, 5vw, 1.6rem) !important;
    color: #e11d48 !important;
}
[data-testid="stMetricLabel"] {
    font-size: clamp(0.65rem, 2.5vw, 0.78rem) !important;
    color: #6b3a4a !important;
}

/* ── Inputs ── */
.stTextInput input,
.stTextArea textarea {
    font-size: clamp(0.88rem, 3.5vw, 1rem) !important;
    border-radius: 10px !important;
}

/* ── Radio horizontal en móvil ── */
.stRadio [role="radiogroup"] {
    display: flex !important;
    flex-wrap: wrap !important;
    gap: 0.5rem !important;
}

/* ── Segmented control ── */
[data-testid="stSegmentedControl"] {
    width: 100% !important;
}
[data-testid="stSegmentedControl"] button {
    font-size: clamp(0.72rem, 2.8vw, 0.85rem) !important;
    padding: 0.3rem 0.5rem !important;
    flex: 1 !important;
}

/* ── Divider ── */
.divider {
    border: none;
    border-top: 1.5px solid #fda4af44;
    margin: 0.8rem 0;
}

/* ── Form submit button ── */
[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(135deg, #e11d48, #f472b6) !important;
    color: white !important;
    border: none !important;
    font-size: clamp(0.9rem, 3.5vw, 1rem) !important;
    padding: 0.7rem !important;
}
</style>
""", unsafe_allow_html=True)


# ── Header ──
st.markdown("""
<div class="cupido-header">
    <div style="font-size:3rem; animation: none;">🫶</div>
    <div class="cupido-title">Registra tu cita en<br/><em>ₛₐₗₐ Dₑ CᵤₚᵢDₒ</em></div>
    <div class="cupido-sub">✨ Donde el amor encuentra su camino ✨</div>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ═══════════════════════════════
#  FORMULARIO DE REGISTRO
# ═══════════════════════════════
st.markdown("### 💌 Nueva cita")

with st.form("form_cita", clear_on_submit=True):
    nombre = st.text_input("👤 Nombre completo", placeholder="¿Cómo te llamas?")

    sexo = st.radio(
        "⚧ Sexo",
        options=["♂ Masculino", "♀ Femenino"],
        horizontal=True
    )

    detalle = st.text_area(
        "📝 Detalle / descripción",
        placeholder="Cuéntanos un poco sobre ti o lo que buscas…",
        height=100
    )

    submitted = st.form_submit_button("💘 Registrar cita", use_container_width=True, type="primary")

if submitted:
    if not nombre.strip():
        st.error("⚠️ Ingresa tu nombre")
    elif not detalle.strip():
        st.error("⚠️ Escribe un detalle")
    else:
        sexo_val = "masculino" if "Masculino" in sexo else "femenino"
        result = sb.table("citas").insert({
            "nombre": nombre.strip(),
            "sexo": sexo_val,
            "detalle": detalle.strip(),
            "estado": "en_proceso"
        }).execute()

        if result.data:
            st.success("✅ ¡Cita registrada con éxito! 💕")
            st.balloons()
        else:
            st.error("❌ Error al registrar. Intenta de nuevo.")

st.markdown("---")

# ═══════════════════════════════
#  LISTADO DE CITAS
# ═══════════════════════════════
st.markdown("### 💞 Citas registradas")

# Filtros
filtro = st.segmented_control(
    "Filtrar por estado",
    options=["Todas", "⏳ En proceso", "💚 Concluidas"],
    default="Todas"
)

# Cargar datos
try:
    resp = sb.table("citas").select("*").order("fecha_registro", desc=True).execute()
    citas = resp.data or []
except Exception as e:
    st.error(f"❌ Error al cargar datos: {e}")
    citas = []

# Filtrar
if filtro == "⏳ En proceso":
    citas_filtradas = [c for c in citas if c["estado"] == "en_proceso"]
elif filtro == "💚 Concluidas":
    citas_filtradas = [c for c in citas if c["estado"] == "concluida"]
else:
    citas_filtradas = citas

# Contador
col1, col2, col3 = st.columns(3)
col1.metric("📋 Total", len(citas))
col2.metric("⏳ En proceso", sum(1 for c in citas if c["estado"] == "en_proceso"))
col3.metric("💚 Concluidas", sum(1 for c in citas if c["estado"] == "concluida"))

st.markdown("")

if not citas_filtradas:
    st.markdown("""
    <div style="text-align:center; padding:2rem; color:#be85a0;">
        <div style="font-size:2.5rem;">💫</div>
        <p>No hay citas en esta categoría</p>
    </div>
    """, unsafe_allow_html=True)
else:
    for cita in citas_filtradas:
        es_concluida = cita["estado"] == "concluida"
        sexo_icon = "♂️" if cita["sexo"] == "masculino" else "♀️"
        badge = '<span class="badge-concluida">💚 Concluida</span>' if es_concluida else '<span class="badge-proceso">⏳ En proceso</span>'

        # Formatear fecha
        try:
            tz = pytz.timezone("America/Lima")
            fecha_dt = datetime.fromisoformat(cita["fecha_registro"].replace("Z", "+00:00"))
            fecha_local = fecha_dt.astimezone(tz)
            fecha_str = fecha_local.strftime("%d %b %Y · %I:%M %p")
        except:
            fecha_str = cita.get("fecha_registro", "")[:16]

        card_class = "reg-card concluida" if es_concluida else "reg-card"

        st.markdown(f"""
        <div class="{card_class}">
            <div class="reg-nombre">{sexo_icon} {cita['nombre']}</div>
            <div class="reg-detalle">{cita['detalle']}</div>
            <div class="reg-fecha">📅 {fecha_str}</div>
            <div style="margin-top:0.5rem">{badge}</div>
        </div>
        """, unsafe_allow_html=True)

        # Botón para cambiar estado
        nuevo_estado = "en_proceso" if es_concluida else "concluida"
        btn_label = "↩️ Marcar En proceso" if es_concluida else "💚 Marcar Concluida"

        if st.button(btn_label, key=f"btn_{cita['id']}"):
            sb.table("citas").update({"estado": nuevo_estado}).eq("id", cita["id"]).execute()
            if nuevo_estado == "concluida":
                st.success("💚 ¡Felicidades, encontró pareja! 🎉")
                st.balloons()
            else:
                st.info("⏳ Volvió a estar en proceso")
            st.rerun()

        st.markdown('<hr class="divider">', unsafe_allow_html=True)