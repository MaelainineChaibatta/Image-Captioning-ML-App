from html import escape
import os 
import requests
import streamlit as st


API_URL = os.getenv("API_URL", "http://localhost:8000/caption")

DETAIL_OPTIONS = {
    "short": "Short",
    "detailed": "Detailed",
    "very_detailed": "Very detailed",
}


st.set_page_config(
    page_title="Image Description Studio",
    page_icon="caption",
    layout="wide",
)

st.markdown(
    """
    <style>
        :root {
            --bg: #f6f8fb;
            --panel: #ffffff;
            --panel-soft: #f1f5f9;
            --text: #172033;
            --muted: #65738a;
            --line: #d9e2ee;
            --accent: #2563eb;
            --accent-dark: #1e40af;
            --success-bg: #e8f7ef;
            --success-text: #166534;
        }

        .stApp {
            background:
                radial-gradient(circle at top left, rgba(37, 99, 235, 0.10), transparent 34rem),
                linear-gradient(135deg, #f8fafc 0%, var(--bg) 48%, #eef6f4 100%);
            color: var(--text);
        }

        .block-container {
            max-width: 1180px;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }

        [data-testid="stSidebar"] {
            background: #0f172a;
            border-right: 1px solid rgba(255, 255, 255, 0.08);
        }

        [data-testid="stSidebar"] * {
            color: #e5edf7;
        }

        [data-testid="stSidebar"] .stSelectbox label,
        [data-testid="stSidebar"] .stFileUploader label {
            color: #cbd5e1;
            font-weight: 700;
        }

        .hero {
            padding: 1.6rem 0 1.2rem;
        }

        .eyebrow {
            color: var(--accent);
            font-size: 0.78rem;
            font-weight: 800;
            letter-spacing: 0.08rem;
            text-transform: uppercase;
            margin-bottom: 0.4rem;
        }

        .hero h1 {
            color: var(--text);
            font-size: clamp(2.2rem, 5vw, 4.4rem);
            line-height: 1.02;
            margin: 0;
            letter-spacing: 0;
        }

        .hero p {
            color: var(--muted);
            font-size: 1.05rem;
            line-height: 1.65;
            max-width: 720px;
            margin: 1rem 0 0;
        }

        .metric-row {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 0.75rem;
            margin: 1.1rem 0 1.6rem;
        }

        .metric {
            background: rgba(255, 255, 255, 0.78);
            border: 1px solid var(--line);
            border-radius: 8px;
            padding: 0.85rem 1rem;
            box-shadow: 0 12px 30px rgba(15, 23, 42, 0.06);
        }

        .metric span {
            display: block;
            color: var(--muted);
            font-size: 0.78rem;
            font-weight: 700;
            text-transform: uppercase;
        }

        .metric strong {
            display: block;
            color: var(--text);
            font-size: 1rem;
            margin-top: 0.18rem;
        }

        .panel {
            background: rgba(255, 255, 255, 0.88);
            border: 1px solid var(--line);
            border-radius: 8px;
            padding: 1.15rem;
            box-shadow: 0 20px 60px rgba(15, 23, 42, 0.08);
            min-height: 420px;
        }

        .panel-title {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 1rem;
            margin-bottom: 0.9rem;
        }

        .panel-title h2 {
            color: var(--text);
            font-size: 1.02rem;
            margin: 0;
            letter-spacing: 0;
        }

        .chip {
            display: inline-flex;
            align-items: center;
            border: 1px solid var(--line);
            border-radius: 999px;
            padding: 0.22rem 0.62rem;
            background: var(--panel-soft);
            color: var(--muted);
            font-size: 0.78rem;
            font-weight: 700;
            white-space: nowrap;
        }

        .caption-box {
            background: #0f172a;
            border: 1px solid rgba(255, 255, 255, 0.10);
            border-radius: 8px;
            color: #eff6ff;
            font-size: 1.05rem;
            line-height: 1.75;
            padding: 1.15rem;
            min-height: 220px;
            box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.06);
        }

        .empty-box {
            align-items: center;
            background: repeating-linear-gradient(
                -45deg,
                rgba(37, 99, 235, 0.04),
                rgba(37, 99, 235, 0.04) 10px,
                rgba(15, 23, 42, 0.02) 10px,
                rgba(15, 23, 42, 0.02) 20px
            );
            border: 1px dashed #afbfd3;
            border-radius: 8px;
            color: var(--muted);
            display: flex;
            font-weight: 700;
            justify-content: center;
            min-height: 320px;
            text-align: center;
        }

        .success-pill {
            background: var(--success-bg);
            border: 1px solid rgba(22, 101, 52, 0.18);
            border-radius: 999px;
            color: var(--success-text);
            display: inline-flex;
            font-size: 0.82rem;
            font-weight: 800;
            margin-bottom: 0.85rem;
            padding: 0.3rem 0.7rem;
        }

        div.stButton > button {
            background: linear-gradient(135deg, var(--accent), var(--accent-dark));
            border: 0;
            border-radius: 8px;
            color: white;
            font-weight: 800;
            height: 3rem;
            width: 100%;
            box-shadow: 0 14px 28px rgba(37, 99, 235, 0.24);
        }

        div.stButton > button:hover {
            border: 0;
            color: white;
            transform: translateY(-1px);
        }

        [data-testid="stFileUploader"] {
            background: rgba(255, 255, 255, 0.04);
            border: 1px solid rgba(255, 255, 255, 0.12);
            border-radius: 8px;
            padding: 0.75rem;
        }

        [data-testid="stImage"] img {
            border-radius: 8px;
            border: 1px solid var(--line);
        }

        @media (max-width: 760px) {
            .metric-row {
                grid-template-columns: 1fr;
            }

            .hero h1 {
                font-size: 2.25rem;
            }

            .panel {
                min-height: auto;
            }
        }
    </style>
    """,
    unsafe_allow_html=True,
)


if "caption_result" not in st.session_state:
    st.session_state.caption_result = None

if "caption_meta" not in st.session_state:
    st.session_state.caption_meta = None


with st.sidebar:
    st.markdown("### Image Studio")
    uploaded_file = st.file_uploader(
        "Image file",
        type=["jpg", "jpeg", "png", "webp"],
        label_visibility="visible",
    )

    detail_choice = st.selectbox(
        "Caption style",
        list(DETAIL_OPTIONS.keys()),
        format_func=DETAIL_OPTIONS.get,
        index=1,
    )

    describe_clicked = st.button(
        "Generate caption",
        disabled=uploaded_file is None,
        use_container_width=True,
    )




st.markdown(
    """
    <section class="hero">
        <div class="eyebrow">Florence-2 Vision Language Model</div>
        <h1>Image Description Studio</h1>
        <p>Upload an image, choose the level of detail, and generate a polished AI caption through your FastAPI backend.</p>
    </section>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    f"""
    <div class="metric-row">
        <div class="metric">
            <span>Model</span>
            <strong>Florence-2 Base</strong>
        </div>
        <div class="metric">
            <span>Style</span>
            <strong>{DETAIL_OPTIONS[detail_choice]}</strong>
        </div>
        <div class="metric">
            <span>Status</span>
            <strong>{"Image ready" if uploaded_file else "Waiting for image"}</strong>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


if describe_clicked and uploaded_file is not None:
    with st.spinner("Analyzing the image..."):
        try:
            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file.getvalue(),
                    uploaded_file.type,
                )
            }
            data = {"detail_level": detail_choice}

            response = requests.post(
                API_URL,
                files=files,
                data=data,
                timeout=300,
            )

            if response.status_code == 200:
                result = response.json()
                st.session_state.caption_result = result["caption"]
                st.session_state.caption_meta = {
                    "filename": result.get("filename", uploaded_file.name),
                    "detail_level": result.get("detail_level", detail_choice),
                }
            else:
                st.session_state.caption_result = None
                st.session_state.caption_meta = None
                st.error(f"API error: {response.status_code} - {response.text}")

        except requests.exceptions.RequestException as error:
            st.session_state.caption_result = None
            st.session_state.caption_meta = None
            st.error(f"Could not reach the backend API: {error}")


left_col, right_col = st.columns([1.05, 0.95], gap="large")

with left_col:
    with st.container(border=True):
        st.markdown(
            """
            <div class="panel-title">
                <h2>Preview</h2>
                <span class="chip">Input image</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if uploaded_file is not None:
            st.image(uploaded_file, use_container_width=True)
        else:
            st.markdown(
                '<div class="empty-box">Upload an image from the sidebar</div>',
                unsafe_allow_html=True,
            )

with right_col:
    with st.container(border=True):
        st.markdown(
            """
            <div class="panel-title">
                <h2>Generated Caption</h2>
                <span class="chip">Output text</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if st.session_state.caption_result:
            st.markdown(
                '<div class="success-pill">Caption generated</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                f'<div class="caption-box">{escape(st.session_state.caption_result)}</div>',
                unsafe_allow_html=True,
            )

            if st.session_state.caption_meta:
                st.caption(
                    f"{st.session_state.caption_meta['filename']} | "
                    f"{DETAIL_OPTIONS.get(st.session_state.caption_meta['detail_level'], 'Detailed')}"
                )
        else:
            st.markdown(
                '<div class="empty-box">Caption will appear here</div>',
                unsafe_allow_html=True,
            )
