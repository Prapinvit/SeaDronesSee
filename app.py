
import streamlit as st
from ultralytics import YOLO
from PIL import Image
from pathlib import Path
import io

st.set_page_config(
    page_title="SeaDronesSee - Neural Duo",
    page_icon="🌊",
    layout="wide"
)

@st.cache_resource
def load_model():
    model_path = Path(__file__).parent / "models" / "best.pt"
    return YOLO(str(model_path))

model = load_model()

st.title("🌊 Person in Water Detection")
st.write("AI-powered swimmer detection using drone imagery.")
st.caption("Pattern Recognition Project | Neural Duo")

# Sidebar
st.sidebar.header("Detection Settings")

confidence = st.sidebar.slider(
    "Confidence Threshold",
    min_value=0.05,
    max_value=0.95,
    value=0.25,
    step=0.05
)

st.sidebar.info(
    "Model: YOLOv8n - Augmented\n\n"
    "Dataset: SeaDronesSee ODV2\n\n"
    "Team: Neural Duo"
)

# Image upload
uploaded_file = st.file_uploader(
    "Upload a drone image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Original Image")
        st.image(image, use_container_width=True)

    if st.button("Detect Swimmers", type="primary"):

        swimmer_id = next(
            i for i, name in model.names.items()
            if name == "swimmer"
        )

        with st.spinner("Detecting swimmers..."):

            results = model.predict(
                source=image,
                conf=confidence,
                imgsz=640,
                classes=[swimmer_id],
                device="cpu",
                verbose=False
            )

            result = results[0]

            annotated = Image.fromarray(
                result.plot()[:, :, ::-1]
            )

            swimmer_count = len(result.boxes)

        st.session_state["detection"] = {
            "image": annotated,
            "count": swimmer_count,
            "confidence": confidence,
            "time": result.speed["inference"],
            "source": uploaded_file.getvalue()
        }

    detection = st.session_state.get("detection")

    if detection and detection["source"] == uploaded_file.getvalue():

        with col2:
            st.subheader("Detection Result")
            st.image(
                detection["image"],
                use_container_width=True
            )

        st.divider()

        m1, m2, m3 = st.columns(3)

        m1.metric(
            "Detected Swimmers",
            detection["count"]
        )

        m2.metric(
            "Confidence Threshold",
            f"{detection['confidence']:.0%}"
        )

        m3.metric(
            "Inference Time",
            f"{detection['time']:.1f} ms"
        )

        if detection["count"] > 0:
            st.success(
                f"{detection['count']} swimmer(s) detected."
            )
        else:
            st.warning(
                "No swimmers detected. "
                "This does not guarantee that nobody is present."
            )

        buffer = io.BytesIO()
        detection["image"].save(buffer, format="PNG")

        st.download_button(
            label="Download Detection Result",
            data=buffer.getvalue(),
            file_name="detection_result.png",
            mime="image/png"
        )

# Model performance
st.divider()
st.subheader("Model Performance")

p1, p2, p3 = st.columns(3)

p1.metric("Swimmer Precision", "61.50%")
p2.metric("Swimmer Recall", "48.38%")
p3.metric("Swimmer AP50", "42.47%")

st.caption(
    "Metrics obtained from the held-out test dataset."
)

st.warning(
    "Research prototype only. "
    "Not intended for operational rescue decisions."
)

st.divider()

st.caption(
    "Developed by Paphinwit Senamontree and Qumber Hasan"
)
