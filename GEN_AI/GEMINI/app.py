import streamlit as st
import streamlit.components.v1 as components
from google import genai
from dotenv import load_dotenv

load_dotenv()
client = genai.Client()

st.set_page_config(page_title="MHT-CET College Predictor", layout="centered")

# --- 1. Full-viewport 3D WebGL (Three.js) Background ---
components.html(
    """
    <script>
    (function() {
        const parentDoc = window.parent.document;
        if (parentDoc.getElementById("mht-3d-bg-script")) return;

        const script = parentDoc.createElement("script");
        script.id = "mht-3d-bg-script";
        script.src = "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js";
        script.onload = () => {
            const THREE = window.parent.THREE;
            if (!THREE) return;

            let canvas = parentDoc.getElementById("mht-3d-canvas");
            if (!canvas) {
                canvas = parentDoc.createElement("canvas");
                canvas.id = "mht-3d-canvas";
                canvas.style.cssText = `
                    position: fixed;
                    inset: 0;
                    width: 100vw;
                    height: 100vh;
                    z-index: 0;
                    pointer-events: none;
                `;
                parentDoc.body.prepend(canvas);
            }

            const renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true });
            renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
            renderer.setSize(window.innerWidth, window.innerHeight);

            const scene = new THREE.Scene();
            scene.fog = new THREE.FogExp2(0x070811, 0.032);

            const camera = new THREE.PerspectiveCamera(
                60,
                window.innerWidth / window.innerHeight,
                0.1,
                100
            );
            camera.position.set(0, 2.2, 11);

            // 3D wireframe terrain / lattice floor
            const planeGeo = new THREE.PlaneGeometry(36, 36, 38, 38);
            planeGeo.rotateX(-Math.PI / 2);
            const pos = planeGeo.attributes.position;
            for (let i = 0; i < pos.count; i++) {
                const x = pos.getX(i);
                const z = pos.getZ(i);
                const wave = Math.sin(x * 0.35) * Math.cos(z * 0.35) * 1.15;
                pos.setY(i, wave - 2.4);
            }
            planeGeo.computeVertexNormals();

            const gridMat = new THREE.MeshBasicMaterial({
                color: 0xffa726,
                wireframe: true,
                transparent: true,
                opacity: 0.16,
            });
            const terrain = new THREE.Mesh(planeGeo, gridMat);
            scene.add(terrain);

            // Floating 3D particles in depth
            const count = 900;
            const positions = new Float32Array(count * 3);
            for (let i = 0; i < count; i++) {
                positions[i * 3] = (Math.random() - 0.5) * 28;
                positions[i * 3 + 1] = (Math.random() - 0.35) * 14;
                positions[i * 3 + 2] = (Math.random() - 0.5) * 28;
            }
            const ptGeo = new THREE.BufferGeometry();
            ptGeo.setAttribute("position", new THREE.BufferAttribute(positions, 3));
            const ptMat = new THREE.PointsMaterial({
                color: 0xffd54f,
                size: 0.09,
                transparent: true,
                opacity: 0.72,
            });
            const particles = new THREE.Points(ptGeo, ptMat);
            scene.add(particles);

            let mouseX = 0, mouseY = 0;
            parentDoc.addEventListener("mousemove", (e) => {
                mouseX = (e.clientX / window.innerWidth - 0.5) * 2;
                mouseY = (e.clientY / window.innerHeight - 0.5) * 2;
            });

            window.addEventListener("resize", () => {
                camera.aspect = window.innerWidth / window.innerHeight;
                camera.updateProjectionMatrix();
                renderer.setSize(window.innerWidth, window.innerHeight);
            });

            const clock = new THREE.Clock();
            function animate() {
                requestAnimationFrame(animate);
                const t = clock.getElapsedTime();

                terrain.rotation.y = t * 0.035;
                particles.rotation.y = -t * 0.025;
                particles.position.y = Math.sin(t * 0.5) * 0.25;

                camera.position.x += (mouseX * 1.6 - camera.position.x) * 0.03;
                camera.position.y += (2.2 - mouseY * 1.1 - camera.position.y) * 0.03;
                camera.lookAt(0, -0.5, 0);

                renderer.render(scene, camera);
            }
            animate();
        };
        parentDoc.head.appendChild(script);
    })();
    </script>
    """,
    height=0,
)

# --- 2. Glass UI + Header ---
st.markdown(
    """
    <style>
    [data-testid="stAppViewContainer"] {
        background: radial-gradient(circle at 50% 0%, #19132b 0%, #070811 72%);
    }
    [data-testid="stAppViewContainer"] > .main,
    [data-testid="stHeader"] {
        position: relative;
        z-index: 1;
        background: transparent;
    }
    .live-header-card {
        text-align: center;
        padding: 26px 20px;
        border-radius: 20px;
        background: rgba(15, 18, 34, 0.68);
        backdrop-filter: blur(14px);
        border: 1px solid rgba(255, 213, 79, 0.35);
        box-shadow: 0 20px 50px rgba(0, 0, 0, 0.65);
        margin-bottom: 22px;
    }
    .live-header-title {
        margin: 0;
        font-size: clamp(1.45rem, 3.1vw, 2.35rem);
        font-weight: 850;
        white-space: nowrap;
        background: linear-gradient(90deg, #ff5f6d, #ffc371, #fff1a8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .live-header-subtitle {
        margin: 8px 0 0 0;
        color: #dbe2f1;
        font-size: 1rem;
    }
    div.stButton > button[kind="primary"] {
        background: linear-gradient(90deg, #ff4b4b, #ffa726);
        color: #0b0d17;
        font-weight: 800;
        border: none;
        border-radius: 12px;
        width: 100%;
        padding: 0.7rem 1.5rem;
    }
    div[data-testid="stTextInput"] input:disabled {
        background: rgba(15, 18, 34, 0.85) !important;
        color: #ffd54f !important;
        -webkit-text-fill-color: #ffd54f !important;
        font-weight: 700 !important;
        border: 1px solid rgba(255, 167, 38, 0.45) !important;
    }
    </style>

    <div class="live-header-card">
        <h1 class="live-header-title">🎓 MHT-CET College Predictor</h1>
        <p class="live-header-subtitle">🧭 Instant CAP college &amp; branch matches from your percentile, category, and Maharashtra district.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- 3. Synced Percentile ---
if "percentile" not in st.session_state:
    st.session_state.percentile = 85.00

def sync_from_slider():
    st.session_state.percentile = st.session_state.p_slider

def sync_from_input():
    st.session_state.percentile = st.session_state.p_input

p = st.session_state.percentile
st.markdown(
    f"""
    <div style="background:rgba(15,18,34,0.72);backdrop-filter:blur(12px);border:1px solid rgba(255,167,38,0.35);border-radius:16px;padding:14px 18px;margin-bottom:8px;">
        <div style="color:#f1f5f9;font-weight:700;">📊 MHT-CET Percentile: <span style="color:#ffd54f;font-size:1.5rem;">{p:.2f}%ile</span></div>
    </div>
    """,
    unsafe_allow_html=True,
)
col_s, col_n = st.columns([3, 1.2])
with col_s:
    st.slider("Slider", 0.0, 100.0, st.session_state.percentile, 0.01, key="p_slider", on_change=sync_from_slider, label_visibility="collapsed")
with col_n:
    st.number_input("Exact", 0.0, 100.0, st.session_state.percentile, 0.01, key="p_input", on_change=sync_from_input, label_visibility="collapsed")
percentile = st.session_state.percentile

# --- 4. Caste & City ---
if "show_caste_box" not in st.session_state:
    st.session_state.show_caste_box = False
if "saved_caste" not in st.session_state:
    st.session_state.saved_caste = None
if "show_city_box" not in st.session_state:
    st.session_state.show_city_box = False
if "saved_city" not in st.session_state:
    st.session_state.saved_city = None

def save_caste():
    st.session_state.saved_caste = st.session_state.temp_caste
    st.session_state.show_caste_box = False

def save_city():
    st.session_state.saved_city = st.session_state.temp_city
    st.session_state.show_city_box = False

if st.button("Select Caste"):
    st.session_state.show_caste_box = True
    st.session_state.saved_caste = None

if st.session_state.show_caste_box:
    with st.container(height=150):
        st.radio("Caste", ["SC", "ST", "OBC", "General", "EWS", "SEBC"], index=None, label_visibility="collapsed", key="temp_caste", on_change=save_caste)

if st.session_state.saved_caste is not None:
    st.text_input("Selected Caste", value=st.session_state.saved_caste, disabled=True)

if st.button("Select City"):
    st.session_state.show_city_box = True
    st.session_state.saved_city = None

if st.session_state.show_city_box:
    maharashtra_districts = [
        "Ahmednagar (Ahilyanagar)", "Akola", "Amravati", "Aurangabad (Chhatrapati Sambhajinagar)",
        "Beed", "Bhandara", "Buldhana", "Chandrapur", "Dhule", "Gondia", "Jalgaon", "Jalna",
        "Kolhapur", "Latur", "Mumbai City", "Mumbai Suburban", "Nagpur", "Nanded", "Nandurbar",
        "Nashik", "Osmanabad (Dharashiv)", "Palghar", "Parbhani", "Pune", "Raigad", "Ratnagiri",
        "Sangli", "Satara", "Sindhudurg", "Solapur", "Thane", "Wardha", "Washim", "Yavatmal",
    ]
    with st.container(height=200):
        st.radio("City", maharashtra_districts, index=None, label_visibility="collapsed", key="temp_city", on_change=save_city)

if st.session_state.saved_city is not None:
    st.text_input("Selected City", value=st.session_state.saved_city, disabled=True)

# --- 5. AI Prediction ---
system_instruction = (
    "You are an expert MHT-CET engineering admission mentor for Maharashtra. "
    "Suggest realistic engineering colleges and branches based on the student's "
    "percentile, category/caste, and preferred district."
)

if st.button("Predict Colleges", type="primary"):
    if not st.session_state.saved_caste or not st.session_state.saved_city:
        st.warning("Please select both Caste and City before predicting.")
    else:
        query = (
            f"I scored {percentile} percentile in MHT-CET. "
            f"My category is {st.session_state.saved_caste} and my preferred district is "
            f"{st.session_state.saved_city}. Suggest suitable engineering colleges and branches."
        )
        try:
            with st.spinner("Finding best colleges for you..."):
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=query,
                    config={
                        "system_instruction": system_instruction,
                        "temperature": 0.3,
                        "max_output_tokens": 2048,
                    },
                )
            st.markdown(response.text)
        except Exception as e:
            st.error(f"Error generating prediction: {e}")