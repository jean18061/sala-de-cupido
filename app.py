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

.stApp {
    background: linear-gradient(135deg, #fff0f5 0%, #fff7f0 50%, #fdf2f8 100%);
}

/* Header */
.cupido-header {
    text-align: center;
    padding: 2rem 1rem 1rem;
}
.cupido-title {
    font-family: 'Playfair Display', serif;
    font-size: 2.2rem;
    color: #e11d48;
    line-height: 1.2;
    margin: 0;
}
.cupido-sub {
    color: #9f1239;
    font-size: 0.95rem;
    margin-top: 0.3rem;
    letter-spacing: 1px;
}

/* Cards */
.cupido-card {
    background: rgba(255,255,255,0.85);
    backdrop-filter: blur(10px);
    border: 1.5px solid #fda4af55;
    border-radius: 18px;
    padding: 1.5rem 1.8rem;
    margin-bottom: 1.2rem;
    box-shadow: 0 6px 30px rgba(225,29,72,0.10);
}

/* Registro card */
.reg-card {
    background: rgba(255,255,255,0.88);
    border: 1.5px solid #fda4af44;
    border-radius: 14px;
    padding: 1rem 1.2rem;
    margin-bottom: 0.7rem;
    box-shadow: 0 3px 14px rgba(225,29,72,0.07);
}
.reg-card.concluida {
    background: linear-gradient(135deg, #f0fdf4, #dcfce7);
    border-color: #86efac88;
}
.reg-nombre {
    font-family: 'Playfair Display', serif;
    font-size: 1.15rem;
    font-weight: 700;
    color: #1a0a0e;
}
.reg-detalle {
    color: #6b3a4a;
    font-size: 0.9rem;
    margin-top: 0.2rem;
}
.reg-fecha {
    color: #be85a0;
    font-size: 0.78rem;
    margin-top: 0.3rem;
}
.badge-proceso {
    display: inline-block;
    background: #fff3cd;
    color: #92400e;
    border-radius: 50px;
    padding: 0.2rem 0.8rem;
    font-size: 0.8rem;
    font-weight: 700;
}
.badge-concluida {
    display: inline-block;
    background: #d1fae5;
    color: #065f46;
    border-radius: 50px;
    padding: 0.2rem 0.8rem;
    font-size: 0.8rem;
    font-weight: 700;
}

/* Botones Streamlit */
.stButton > button {
    border-radius: 12px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 600 !important;
    transition: all 0.2s !important;
}

/* Divider */
.divider {
    border: none;
    border-top: 1.5px solid #fda4af44;
    margin: 1rem 0;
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