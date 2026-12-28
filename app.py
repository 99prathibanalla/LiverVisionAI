
from io import BytesIO
from pathlib import Path

import numpy as np
import streamlit as st
from PIL import Image, ImageDraw, ImageOps
from ultralytics import YOLO

APP_DIR = Path(__file__).parent
IMAGE_SIZE = 640  # same size used for training

CLASS_INFO = {
    "ballooning": "Swollen, pale liver cells. A sign of cell injury.",
    "fibrosis": "Scar tissue built up from ongoing liver damage.",
    "inflammation": "Clusters of immune cells in the liver tissue.",
    "steatosis": "Fat droplets inside liver cells (fatty liver).",
}

BORDER, PURPLE = "#e0185e", "#5b14c4"


def draw_illustration(name):
    """Return a simple drawing of how each abnormality looks on a stained slide."""
    image = Image.new("RGBA", (400, 400), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)

    def circle(x, y, r, fill, outline=None, width=1):
        draw.ellipse(
            (x - r, y - r, x + r, y + r),
            fill=fill,
            outline=outline,
            width=width
        )

    if name == "ballooning":
        circle(200, 200, 160, "#ffb3d1", BORDER, 10)
        circle(235, 175, 28, PURPLE)
        for x, y in [(150, 170), (170, 260), (250, 255), (205, 120), (130, 225)]:
            circle(x, y, 14, "#ff5c9a")

    elif name == "fibrosis":
        for offset in range(-36, 37, 12):
            points = [
                (0, 290 + offset),
                (110, 230 + offset),
                (200, 225 + offset),
                (290, 140 + offset),
                (400, 100 + offset)
            ]
            draw.line(
                points,
                fill="#e0185e" if offset % 24 else "#ff6fa5",
                width=9
            )

    elif name == "inflammation":
        for x, y in [
            (160, 150), (200, 135), (240, 160), (145, 195),
            (185, 180), (225, 200), (265, 205), (165, 230),
            (205, 235), (245, 245), (190, 270), (130, 160),
            (275, 165), (220, 105)
        ]:
            circle(x, y, 23, "#6a1fe0", "#b794ff", 4)

    elif name == "steatosis":
        for x, y, r in [
            (110, 120, 62), (270, 105, 48), (225, 250, 85),
            (80, 290, 42), (345, 215, 35), (340, 340, 45)
        ]:
            circle(x, y, r, "#ffd23f", "#f07c00", 10)

    return image.resize((180, 180), Image.LANCZOS)


# ---------- Page Configuration ----------

st.set_page_config(
    page_title="LiverVision AI",
    page_icon="🔬",
    layout="wide"
)


# ---------- Load YOLO Model ----------

@st.cache_resource
def load_model(path):
    return YOLO(path)


# ---------- Sidebar ----------

with st.sidebar:
    st.header("⚙️ Configuration")

    night_mode = st.toggle("🌙 Night mode", value=False)

    model_name = st.text_input("YOLO Model", "best.pt")

    confidence = st.slider(
        "Model Confidence",
        0.05,
        0.95,
        0.25,
        0.05
    )

    st.subheader("Detection Classes")

    for name in CLASS_INFO:
        st.markdown(f"- {name.title()}")


# ---------- Main Page Theme ----------

page, panel, text_color, border = (
    ("#0e1117", "#262730", "#ffffff", "#5a5c6b")
    if night_mode
    else ("#ffffff", "#f0f2f6", "#111111", "#b8bcc8")
)

st.markdown(
    f"""
    <style>
    .block-container {{
        padding-top: 2.5rem;
        padding-bottom: 1rem;
    }}

    h1 {{
        padding: 0 !important;
        font-size: 2.2rem !important;
    }}

    .card-text {{
        font-size: 0.85rem;
        line-height: 1.35;
    }}

    .stApp, [data-testid="stHeader"] {{
        background: {page};
        color: {text_color};
    }}

    [data-testid="stSidebar"] {{
        background: {panel};
    }}

    .stApp :is(h1, h2, h3, h4, h5, p, li, label, small, b, .card-text),
    [data-testid="stHeader"] *,
    [data-testid="stMetricValue"] {{
        color: {text_color} !important;
    }}

    [data-testid="stCaptionContainer"] {{
        opacity: 1;
    }}

    [data-testid="stVerticalBlockBorderWrapper"],
    hr {{
        border-color: {border} !important;
    }}

    [data-baseweb="input"],
    [data-baseweb="base-input"],
    .stApp input,
    [data-testid="stFileUploaderDropzone"],
    .stApp button[data-testid^="stBaseButton"] {{
        background: {panel} !important;
        color: {text_color} !important;
    }}

    [data-testid="stSidebar"] :is(
        [data-baseweb="input"],
        [data-baseweb="base-input"],
        input
    ) {{
        background: {page} !important;
    }}

    [data-testid="stFileUploaderDropzone"] *,
    .stApp button[data-testid^="stBaseButton"] * {{
        color: {text_color} !important;
    }}

    [data-testid="stFileUploaderDropzone"],
    .stApp button[data-testid="stBaseButton-secondary"] {{
        border: 1px solid {border} !important;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------- Header ----------

st.title("🔬 LiverVision AI")

st.write(
    "LiverVision AI uses a YOLO model to detect abnormalities "
    "in liver histopathology images."
)


# ---------- Abnormality Types ----------

st.markdown("##### Liver Abnormality Types")

for column, (name, meaning) in zip(
    st.columns(4),
    CLASS_INFO.items()
):
    with column.container(border=True):

        picture, text = st.columns(
            [1, 3],
            vertical_alignment="center"
        )

        picture.image(
            draw_illustration(name),
            width=55
        )

        text.markdown(
            f'<div class="card-text"><b>{name.title()}</b><br>{meaning}</div>',
            unsafe_allow_html=True,
        )


# ---------- Model Loading ----------

model_path = APP_DIR / model_name.strip()

if not model_path.is_file():
    st.error(
        f"Model file '{model_name}' not found. "
        "Put it in the same folder as app.py."
    )
    st.stop()

try:
    model = load_model(str(model_path))

except Exception as error:
    st.error(f"Could not load the model: {error}")
    st.stop()

st.caption("✅ YOLO model loaded successfully!")


# ---------- Image Upload ----------

uploaded_file = st.file_uploader(
    "Upload Liver Histopathology Image",
    type=["jpg", "jpeg", "png"]
)


# ---------- Image Prediction ----------

if uploaded_file is not None:

    try:
        image = ImageOps.exif_transpose(
            Image.open(uploaded_file)
        ).convert("RGB")

    except Exception:
        st.error(
            "This file could not be read. "
            "Please upload a valid JPG or PNG image."
        )
        st.stop()

    with st.spinner("Detecting abnormalities..."):

        result = model.predict(
            source=image,
            conf=confidence,
            imgsz=IMAGE_SIZE,
            device="cpu",
            verbose=False
        )[0]

    # YOLO plot returns BGR, convert to RGB
    detected_image = np.ascontiguousarray(
        result.plot()[..., ::-1]
    )

    # ---------- Display Images ----------

    left, right = st.columns(2)

    with left:
        st.subheader("Original Image")
        st.image(
            image,
            use_container_width=True
        )

    with right:
        st.subheader("Detected Image")
        st.image(
            detected_image,
            use_container_width=True
        )

    # ---------- Detection Summary ----------

    st.subheader("Detection Summary")

    if result.boxes is not None and len(result.boxes) > 0:

        class_names = [
            str(result.names[int(c)]).lower()
            for c in result.boxes.cls.tolist()
        ]

        scores = result.boxes.conf.tolist()

    else:
        class_names = []
        scores = []

    st.write(f"**Total detections: {len(class_names)}**")

    parts = []

    for name in CLASS_INFO:

        class_scores = [
            score
            for detected_name, score in zip(class_names, scores)
            if detected_name == name
        ]

        part = f"**{name.title()}**: {len(class_scores)}"

        if class_scores:
            part += f" (highest {max(class_scores):.0%})"

        parts.append(part)

    st.markdown(" | ".join(parts))

    if not class_names:
        st.info(
            "No abnormalities detected at this confidence level. "
            "Try lowering the slider. This does not mean the tissue is healthy."
        )

    # ---------- Download Detected Image ----------

    buffer = BytesIO()

    Image.fromarray(detected_image).save(
        buffer,
        format="PNG"
    )

    st.download_button(
        "⬇️ Download detected image",
        data=buffer.getvalue(),
        file_name=f"{Path(uploaded_file.name).stem}_detected.png",
        mime="image/png",
    )


# ---------- Footer ----------

st.divider()

st.caption(
    "LiverVision AI | YOLO + Streamlit | "
    "Research prototype, not for medical diagnosis."
)
