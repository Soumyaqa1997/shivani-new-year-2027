import base64
import io
from pathlib import Path
from PIL import Image, ImageOps
import streamlit as st
import streamlit.components.v1 as components

# -----------------------------------------------------------------------------
# PAGE CONFIGURATION
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Shivani ❤️ My Forever Love",
    page_icon="❤️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Relative paths (works seamlessly on Streamlit Community Cloud)
BASE_DIR = Path(__file__).parent
PHOTOS_DIR = BASE_DIR / "assets" / "photos"
MUSIC_DIR = BASE_DIR / "assets" / "music"

# -----------------------------------------------------------------------------
# SESSION STATE
# -----------------------------------------------------------------------------
if "opened" not in st.session_state:
    st.session_state.opened = False
if "heart_burst" not in st.session_state:
    st.session_state.heart_burst = 0


# -----------------------------------------------------------------------------
# IMAGE & AUDIO HELPERS (OPTIMIZED FOR MOBILE)
# -----------------------------------------------------------------------------
@st.cache_data(show_spinner=False)
def optimize_image_to_base64(image_bytes: bytes, max_width: int = 850) -> str:
    """Fix Android EXIF rotation, resize, compress to JPEG, and return base64."""
    img = Image.open(io.BytesIO(image_bytes))
    img = ImageOps.exif_transpose(img)
    if img.mode in ("RGBA", "P"):
        img = img.convert("RGB")
    if img.width > max_width:
        ratio = max_width / float(img.width)
        new_height = int(float(img.height) * ratio)
        img = img.resize((max_width, new_height), Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=82, optimize=True)
    return base64.b64encode(buf.getvalue()).decode("utf-8")


def load_saved_photos() -> list[dict]:
    """Load pre-uploaded photos from assets/photos/ AND the repo root folder."""
    photos = []
    valid_exts = {".jpg", ".jpeg", ".png", ".webp"}
    search_dirs = [PHOTOS_DIR, BASE_DIR]
    seen = set()

    for directory in search_dirs:
        if directory.exists():
            for path in sorted(directory.iterdir()):
                if (
                    path.is_file()
                    and path.suffix.lower() in valid_exts
                    and path.name not in seen
                ):
                    try:
                        b64 = optimize_image_to_base64(path.read_bytes())
                        stem = path.stem
                        # Use a romantic caption for generic phone camera filenames
                        if stem.upper().startswith(("IMG", "PXL", "DSC", "1000", "WA")):
                            caption = "Our Special Moment ❤️"
                        else:
                            caption = stem.replace("_", " ").replace("-", " ").title()
                        photos.append({"b64": b64, "caption": caption})
                        seen.add(path.name)
                    except Exception:
                        continue
    return photos


def load_saved_music_base64() -> str | None:
    """Load optional background MP3 from assets/music/ or repo root if present."""
    for directory in [MUSIC_DIR, BASE_DIR]:
        if directory.exists():
            for path in sorted(directory.iterdir()):
                if path.is_file() and path.suffix.lower() in {".mp3", ".m4a", ".ogg", ".wav"}:
                    return base64.b64encode(path.read_bytes()).decode("utf-8")
    return None


# -----------------------------------------------------------------------------
# GLOBAL MOBILE-FIRST ROMANTIC CSS + ANIMATED HEARTS & GLOWING STARS
# -----------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Great+Vibes&family=Playfair+Display:ital,wght@0,500;0,700;1,500&family=Poppins:wght@300;400;500;600&display=swap');

    /* Prevent horizontal scrolling across all Android screen sizes */
    html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"], .main {
        overflow-x: hidden !important;
        max-width: 100vw !important;
        background: radial-gradient(circle at top, #1f1035 0%, #0d0718 55%, #07040d 100%) !important;
        color: #fff5f8 !important;
        font-family: 'Poppins', sans-serif !important;
    }

    /* Hide default Streamlit chrome for a native mobile app feel */
    #MainMenu, footer, header, [data-testid="stToolbar"], [data-testid="stDecoration"] {
        visibility: hidden !important;
        height: 0 !important;
        display: none !important;
    }

    .block-container {
        padding: 1.2rem 1rem 3rem 1rem !important;
        max-width: 520px !important;
        margin: 0 auto !important;
    }

    /* Animated Glowing Stars Layer */
    .stars-bg {
        position: fixed;
        inset: 0;
        pointer-events: none;
        z-index: 0;
        overflow: hidden;
    }
    .star {
        position: absolute;
        width: 3px;
        height: 3px;
        background: #ffe8f0;
        border-radius: 50%;
        box-shadow: 0 0 8px 2px rgba(255, 210, 230, 0.85);
        animation: twinkle 3.2s infinite ease-in-out alternate;
    }
    @keyframes twinkle {
        0% { opacity: 0.2; transform: scale(0.8); }
        100% { opacity: 1; transform: scale(1.35); }
    }

    /* Lightweight Floating Hearts Layer */
    .hearts-bg {
        position: fixed;
        inset: 0;
        pointer-events: none;
        z-index: 0;
        overflow: hidden;
    }
    .float-heart {
        position: absolute;
        bottom: -40px;
        font-size: 18px;
        opacity: 0;
        animation: floatUp 9s linear infinite;
        will-change: transform, opacity;
    }
    @keyframes floatUp {
        0% { transform: translateY(0) scale(0.8); opacity: 0; }
        15% { opacity: 0.55; }
        85% { opacity: 0.35; }
        100% { transform: translateY(-105vh) scale(1.2); opacity: 0; }
    }

    /* Typography */
    .script-title {
        font-family: 'Great Vibes', cursive !important;
        font-size: clamp(2.5rem, 10vw, 3.4rem);
        line-height: 1.15;
        text-align: center;
        background: linear-gradient(135deg, #ffd1dc 0%, #ff6b9d 50%, #ffd98e 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0.4rem 0;
        filter: drop-shadow(0 2px 12px rgba(255, 77, 121, 0.35));
    }

    .serif-heading {
        font-family: 'Playfair Display', serif !important;
        font-size: clamp(1.35rem, 5.5vw, 1.75rem);
        text-align: center;
        color: #ffe3ec;
        margin: 1.4rem 0 0.7rem 0;
        letter-spacing: 0.4px;
    }

    .sub-pill {
        display: inline-block;
        padding: 6px 16px;
        border-radius: 999px;
        background: rgba(255, 77, 121, 0.16);
        border: 1px solid rgba(255, 133, 162, 0.4);
        color: #ffb8cc;
        font-size: 0.8rem;
        letter-spacing: 1.4px;
        text-transform: uppercase;
        margin-bottom: 0.8rem;
    }

    /* Glassmorphism Romantic Cards */
    .love-card {
        position: relative;
        z-index: 1;
        background: linear-gradient(160deg, rgba(42, 22, 68, 0.72), rgba(20, 11, 36, 0.86));
        border: 1px solid rgba(255, 150, 185, 0.25);
        border-radius: 22px;
        padding: 1.45rem 1.25rem;
        margin: 1rem 0;
        box-shadow: 0 12px 34px rgba(0, 0, 0, 0.42), inset 0 1px 0 rgba(255, 255, 255, 0.08);
        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);
    }

    .letter-text {
        font-size: 0.98rem;
        line-height: 1.8;
        color: #f8e6ee;
        font-weight: 300;
    }

    .promise-item {
        background: rgba(255, 77, 121, 0.09);
        border-left: 3px solid #ff5c8a;
        border-radius: 12px;
        padding: 0.85rem 1rem;
        margin-bottom: 0.75rem;
        font-size: 0.95rem;
        line-height: 1.55;
        color: #fff0f5;
    }

    .promise-item strong {
        color: #ffd1dc;
        display: block;
        margin-bottom: 2px;
    }

    /* Large Touch-Friendly Buttons */
    div.stButton > button {
        width: 100% !important;
        min-height: 56px !important;
        border-radius: 999px !important;
        border: none !important;
        background: linear-gradient(135deg, #ff3e78 0%, #ff6b9d 50%, #e63973 100%) !important;
        color: #ffffff !important;
        font-family: 'Poppins', sans-serif !important;
        font-size: 1.05rem !important;
        font-weight: 600 !important;
        letter-spacing: 0.4px !important;
        box-shadow: 0 8px 24px rgba(255, 62, 120, 0.45) !important;
        transition: transform 0.2s ease, box-shadow 0.2s ease !important;
    }
    div.stButton > button:active {
        transform: scale(0.97) !important;
    }

    /* Touch-friendly File Uploader */
    [data-testid="stFileUploader"] {
        background: rgba(255, 255, 255, 0.04);
        border: 1px dashed rgba(255, 133, 162, 0.45);
        border-radius: 18px;
        padding: 0.6rem;
    }

    .opening-wrap {
        min-height: 76vh;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        text-align: center;
        padding: 1rem 0.5rem;
    }

    .pulse-heart {
        font-size: 3.4rem;
        animation: heartbeat 1.5s infinite ease-in-out;
        margin-bottom: 0.6rem;
    }
    @keyframes heartbeat {
        0%, 100% { transform: scale(1); }
        25% { transform: scale(1.16); }
        45% { transform: scale(1); }
        65% { transform: scale(1.12); }
    }

    .final-sign {
        font-family: 'Great Vibes', cursive;
        font-size: 2.1rem;
        color: #ffd1dc;
        text-align: center;
        margin-top: 0.8rem;
    }
    </style>

    <div class="stars-bg">
        <div class="star" style="top:8%; left:14%; animation-delay:0s;"></div>
        <div class="star" style="top:16%; left:78%; animation-delay:0.7s;"></div>
        <div class="star" style="top:28%; left:32%; animation-delay:1.3s;"></div>
        <div class="star" style="top:42%; left:88%; animation-delay:0.4s;"></div>
        <div class="star" style="top:55%; left:12%; animation-delay:1.9s;"></div>
        <div class="star" style="top:68%; left:72%; animation-delay:1.1s;"></div>
        <div class="star" style="top:82%; left:24%; animation-delay:0.5s;"></div>
        <div class="star" style="top:90%; left:82%; animation-delay:1.6s;"></div>
    </div>

    <div class="hearts-bg">
        <div class="float-heart" style="left:10%; animation-delay:0s;">❤️</div>
        <div class="float-heart" style="left:30%; animation-delay:2.5s;">✨</div>
        <div class="float-heart" style="left:55%; animation-delay:4.5s;">💖</div>
        <div class="float-heart" style="left:78%; animation-delay:1.8s;">💕</div>
        <div class="float-heart" style="left:90%; animation-delay:6.2s;">✨</div>
    </div>
    """,
    unsafe_allow_html=True,
)


# -----------------------------------------------------------------------------
# STAGE A: ANIMATED ROMANTIC OPENING SCREEN
# -----------------------------------------------------------------------------
if not st.session_state.opened:
    st.markdown(
        """
        <div class="opening-wrap">
            <div class="pulse-heart">❤️</div>
            <div class="sub-pill">Happy New Year 2027</div>
            <div class="script-title">Shivani ❤️<br>My Forever Love</div>
            <p style="color:#e9d5e2; font-size:0.98rem; max-width:320px; line-height:1.7; margin:0.9rem auto 1.4rem auto;">
                Before 2027 begins, I made a little corner of the internet just for you—filled with my heart, our memories, and my promises to you.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.button("✨ Open Your Surprise ✨", key="open_btn"):
        st.session_state.opened = True
        st.rerun()

    st.stop()


# -----------------------------------------------------------------------------
# STAGE B: MAIN CINEMATIC EXPERIENCE
# -----------------------------------------------------------------------------
st.markdown(
    """
    <div style="text-align:center; margin-top:0.2rem;">
        <div class="sub-pill">New Year 2027 • Just For You</div>
        <div class="script-title">Shivani ❤️ My Forever Love</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# 1. OPTIONAL BACKGROUND MUSIC WITH PLAY / PAUSE CONTROLS
# -----------------------------------------------------------------------------
music_b64 = load_saved_music_base64()

music_html = f"""
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
  body {{
    margin: 0;
    padding: 4px;
    background: transparent;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    display: flex;
    justify-content: center;
  }}
  .music-bar {{
    width: 100%;
    max-width: 480px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding: 10px 14px;
    border-radius: 999px;
    background: rgba(42, 22, 68, 0.85);
    border: 1px solid rgba(255, 133, 162, 0.35);
    color: #fff0f5;
    box-sizing: border-box;
  }}
  .music-info {{
    display: flex;
    align-items: center;
    gap: 10px;
    font-size: 13.5px;
    color: #ffd9e6;
  }}
  .play-btn {{
    min-width: 96px;
    height: 40px;
    border-radius: 999px;
    border: none;
    background: linear-gradient(135deg, #ff3e78, #ff759f);
    color: white;
    font-weight: 600;
    font-size: 13.5px;
    cursor: pointer;
    box-shadow: 0 4px 12px rgba(255, 62, 120, 0.4);
  }}
</style>
</head>
<body>
  <div class="music-bar">
    <div class="music-info">
      <span>🎵</span>
      <span id="statusText">Romantic Background Music</span>
    </div>
    <button class="play-btn" id="toggleBtn" onclick="toggleMusic()">▶ Play</button>
  </div>
  {"<audio id='bgAudio' loop src='data:audio/mpeg;base64," + music_b64 + "'></audio>" if music_b64 else ""}

  <script>
    let playing = false;
    let ctx = null;
    let melodyTimer = null;
    const hasMp3 = {"true" if music_b64 else "false"};

    // Soft built-in romantic chime melody if no MP3 is uploaded
    const notes = [261.63, 329.63, 392.00, 523.25, 493.88, 392.00, 329.63, 293.66];
    let step = 0;

    function playNote() {{
      if (!ctx) return;
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = 'sine';
      osc.frequency.setValueAtTime(notes[step % notes.length], ctx.currentTime);
      gain.gain.setValueAtTime(0.001, ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.08, ctx.currentTime + 0.15);
      gain.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + 1.3);
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start();
      osc.stop(ctx.currentTime + 1.35);
      step++;
    }}

    function toggleMusic() {{
      const btn = document.getElementById('toggleBtn');
      const status = document.getElementById('statusText');
      if (hasMp3) {{
        const audio = document.getElementById('bgAudio');
        if (!playing) {{
          audio.play();
          playing = true;
          btn.textContent = '⏸ Pause';
          status.textContent = 'Playing Our Song...';
        }} else {{
          audio.pause();
          playing = false;
          btn.textContent = '▶ Play';
          status.textContent = 'Music Paused';
        }}
      }} else {{
        if (!playing) {{
          ctx = new (window.AudioContext || window.webkitAudioContext)();
          playNote();
          melodyTimer = setInterval(playNote, 900);
          playing = true;
          btn.textContent = '⏸ Pause';
          status.textContent = 'Playing Soft Melody...';
        }} else {{
          clearInterval(melodyTimer);
          if (ctx) ctx.close();
          ctx = null;
          playing = false;
          btn.textContent = '▶ Play';
          status.textContent = 'Melody Paused';
        }}
      }}
    }}
  </script>
</body>
</html>
"""
components.html(music_html, height=70)


# -----------------------------------------------------------------------------
# 2. NEW YEAR 2027 CELEBRATION & INTERACTIVE FIREWORKS
# -----------------------------------------------------------------------------
st.markdown('<div class="serif-heading">🎆 Goodbye 2026 & Welcome 2027 🎆</div>', unsafe_allow_html=True)

fireworks_html = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
  body {
    margin: 0;
    padding: 0;
    background: transparent;
    overflow: hidden;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  }
  .fw-card {
    position: relative;
    width: 100%;
    height: 250px;
    border-radius: 22px;
    overflow: hidden;
    background: radial-gradient(circle at bottom, #261242 0%, #090512 85%);
    border: 1px solid rgba(255, 180, 200, 0.28);
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45);
  }
  canvas {
    width: 100%;
    height: 100%;
    display: block;
  }
  .fw-overlay {
    position: absolute;
    inset: 0;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    pointer-events: none;
    text-align: center;
    padding: 12px;
  }
  .year-text {
    font-size: 46px;
    font-weight: 800;
    letter-spacing: 4px;
    background: linear-gradient(135deg, #fff1c1, #ff759f, #ffd166);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    text-shadow: 0 0 24px rgba(255, 117, 159, 0.45);
    margin: 0;
  }
  .tap-hint {
    margin-top: 6px;
    font-size: 12.5px;
    color: rgba(255, 232, 240, 0.85);
    background: rgba(0, 0, 0, 0.35);
    padding: 4px 12px;
    border-radius: 999px;
  }
</style>
</head>
<body>
  <div class="fw-card" id="fwBox">
    <canvas id="fwCanvas"></canvas>
    <div class="fw-overlay">
      <div class="year-text">2027</div>
      <div class="tap-hint">✨ Tap anywhere to launch fireworks ✨</div>
    </div>
  </div>

  <script>
    const canvas = document.getElementById('fwCanvas');
    const ctx = canvas.getContext('2d');
    const box = document.getElementById('fwBox');

    function resize() {
      canvas.width = box.clientWidth;
      canvas.height = box.clientHeight;
    }
    resize();
    window.addEventListener('resize', resize);

    const colors = ['#ff4d79', '#ffd166', '#ff9ebb', '#a8dadc', '#ffffff', '#f78fb3'];
    let particles = [];

    function burst(x, y) {
      const count = 26;
      const color = colors[Math.floor(Math.random() * colors.length)];
      for (let i = 0; i < count; i++) {
        const angle = (Math.PI * 2 * i) / count;
        const speed = 1.4 + Math.random() * 2.8;
        particles.push({
          x, y,
          vx: Math.cos(angle) * speed,
          vy: Math.sin(angle) * speed,
          alpha: 1,
          color,
          size: 1.8 + Math.random() * 1.8
        });
      }
    }

    box.addEventListener('pointerdown', (e) => {
      const rect = canvas.getBoundingClientRect();
      burst(e.clientX - rect.left, e.clientY - rect.top);
    });

    // Gentle automatic fireworks every 1.4s
    setInterval(() => {
      burst(
        canvas.width * (0.18 + Math.random() * 0.64),
        canvas.height * (0.18 + Math.random() * 0.48)
      );
    }, 1400);

    function animate() {
      ctx.fillStyle = 'rgba(9, 5, 18, 0.22)';
      ctx.fillRect(0, 0, canvas.width, canvas.height);

      for (let i = particles.length - 1; i >= 0; i--) {
        const p = particles[i];
        p.x += p.vx;
        p.y += p.vy;
        p.vy += 0.035;
        p.alpha -= 0.018;

        if (p.alpha <= 0) {
          particles.splice(i, 1);
          continue;
        }
        ctx.globalAlpha = p.alpha;
        ctx.fillStyle = p.color;
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.size, 0, Math.PI * 2);
        ctx.fill();
      }
      ctx.globalAlpha = 1;
      requestAnimationFrame(animate);
    }
    burst(canvas.width * 0.5, canvas.height * 0.35);
    animate();
  </script>
</body>
</html>
"""
components.html(fireworks_html, height=265)


# -----------------------------------------------------------------------------
# 3. PERSONALIZED LOVE LETTER
# -----------------------------------------------------------------------------
st.markdown('<div class="serif-heading">💌 A Letter For You, Shivani</div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="love-card">
        <div class="letter-text">
            My Dearest Shivani,<br><br>
            As the clock turns to <strong>2027</strong>, I just want to pause and thank you for being the warmth in my everyday life, the smile I look forward to, and the calm in every storm.<br><br>
            Every ordinary day becomes extraordinary simply because I get to share it with you. Your kindness, your laughter, and the quiet strength you carry make me fall in love with you all over again.<br><br>
            Here is to another year of late-night talks, shared dreams, silly jokes, and holding hands through everything life brings our way. Thank you for being my wife, my best friend, and my forever home.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# -----------------------------------------------------------------------------
# 4. UPLOAD FROM MOBILE GALLERY + SWIPE-FRIENDLY MEMORIES GALLERY
# -----------------------------------------------------------------------------
st.markdown('<div class="serif-heading">📸 Our Favorite Memories</div>', unsafe_allow_html=True)

uploaded_files = st.file_uploader(
    "Tap to add photos directly from your phone gallery",
    type=["jpg", "jpeg", "png", "webp"],
    accept_multiple_files=True,
    help="Photos stay private in this session and are optimized automatically for mobile.",
)

all_photos = load_saved_photos()
if uploaded_files:
    for f in uploaded_files:
        try:
            b64 = optimize_image_to_base64(f.getvalue())
            all_photos.append({"b64": b64, "caption": "Our Special Moment ❤️"})
        except Exception:
            continue

if all_photos:
    slides_html = ""
    for idx, photo in enumerate(all_photos):
        slides_html += f"""
        <div class="slide">
            <img src="data:image/jpeg;base64,{photo['b64']}" alt="Memory {idx + 1}" loading="lazy" />
            <div class="caption">{photo['caption']} ({idx + 1}/{len(all_photos)})</div>
        </div>
        """

    carousel_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
      body {{
        margin: 0;
        padding: 0;
        background: transparent;
        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
        overflow: hidden;
      }}
      .carousel {{
        display: flex;
        overflow-x: auto;
        scroll-snap-type: x mandatory;
        -webkit-overflow-scrolling: touch;
        gap: 12px;
        padding: 4px 2px 10px 2px;
        scrollbar-width: none;
      }}
      .carousel::-webkit-scrollbar {{ display: none; }}
      .slide {{
        flex: 0 0 100%;
        scroll-snap-align: center;
        border-radius: 20px;
        overflow: hidden;
        background: #170d26;
        border: 1px solid rgba(255, 150, 185, 0.3);
        box-shadow: 0 10px 26px rgba(0,0,0,0.45);
      }}
      .slide img {{
        width: 100%;
        height: 310px;
        object-fit: cover;
        display: block;
      }}
      .caption {{
        padding: 10px 14px;
        text-align: center;
        font-size: 13.5px;
        color: #ffe3ec;
        background: linear-gradient(180deg, rgba(23,13,38,0.9), rgba(14,8,24,1));
      }}
      .swipe-hint {{
        text-align: center;
        font-size: 12px;
        color: #d9b8c8;
        margin-top: 2px;
      }}
    </style>
    </head>
    <body>
      <div class="carousel">
        {slides_html}
      </div>
      <div class="swipe-hint">👈 Swipe left or right to browse memories 👉</div>
    </body>
    </html>
    """
    components.html(carousel_html, height=390)
else:
    st.markdown(
        """
        <div class="love-card" style="text-align:center; padding:1.2rem;">
            <div style="font-size:2rem;">🖼️</div>
            <p style="color:#e9d5e2; font-size:0.92rem; margin:0.5rem 0 0 0;">
                Tap <strong>Browse files</strong> above to select our favorite photos from your Android gallery and see them in a swipeable album!
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


# -----------------------------------------------------------------------------
# 5. ROMANTIC PROMISES FOR 2027
# -----------------------------------------------------------------------------
st.markdown('<div class="serif-heading">💍 My Promises To You In 2027</div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="love-card">
        <div class="promise-item">
            <strong>1. Always Choose You</strong>
            In every mood, every season, and every busy day, I promise to always choose you first.
        </div>
        <div class="promise-item">
            <strong>2. Listen With My Whole Heart</strong>
            To hear not just your words, but your silences, your dreams, and the little things that matter to you.
        </div>
        <div class="promise-item">
            <strong>3. Make Time For Us</strong>
            More unhurried evenings, more laughter, and more memories that belong only to the two of us.
        </div>
        <div class="promise-item">
            <strong>4. Stand Beside You Forever</strong>
            To be your biggest cheerleader on bright days and your safest place on hard ones.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# -----------------------------------------------------------------------------
# 6. FINAL LOVE MESSAGE & INTERACTIVE CELEBRATION
# -----------------------------------------------------------------------------
st.markdown(
    """
    <div class="love-card" style="text-align:center; border-color: rgba(255, 117, 159, 0.5);">
        <div style="font-size:2.1rem; margin-bottom:0.4rem;">💖✨🥂</div>
        <div class="serif-heading" style="margin-top:0;">Happy New Year 2027, Shivani!</div>
        <p class="letter-text" style="margin-bottom:0.4rem;">
            No matter how many years pass, my favorite place in the entire world will always be right next to you.
        </p>
        <div class="final-sign">Forever Yours ❤️</div>
    </div>
    """,
    unsafe_allow_html=True,
)

if st.button("💖 Tap For A Shower of Love 💖", key="love_btn"):
    st.session_state.heart_burst += 1
    st.balloons()
    st.success("Sending you a million hugs, kisses, and all my love for 2027, Shivani! ❤️")
