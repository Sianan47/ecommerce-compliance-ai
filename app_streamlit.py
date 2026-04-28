import streamlit as st
from summarizer import summarize_text
import PyPDF2
import time  # ✅ NEW

st.set_page_config(page_title="Compliance Summarizer", layout="wide")

# 🔹 Custom styling
st.markdown("""
<style>
.main {
    background-color: #f9fafb;
}
.block-container {
    padding-top: 2rem;
}
.summary-box {
    padding: 18px;
    border-radius: 12px;
    background-color: #ffffff;
    border: 1px solid #e5e7eb;
    color: #000000;
}
.keyword-badge {
    padding: 6px 12px;
    margin: 4px;
    border-radius: 8px;
    background-color: #e5e7eb;
    color: #000000;
    font-size: 15px;
    display: inline-block;
}
</style>
""", unsafe_allow_html=True)

# 🔹 Header
st.markdown("## Compliance AI Summarizer")
st.markdown("Generate structured summaries with compliance insights.")
st.divider()

tab1, tab2, tab3 = st.tabs(["Text Input", "Text File", "PDF Document"])

# -------------------- TAB 1 --------------------
with tab1:
    text_input = st.text_area("Enter your document text:")

    if st.button("Generate Summary", key="text_btn"):
        if text_input.strip() == "":
            st.warning("Please enter some text")
        else:
            with st.spinner("Analyzing document..."):

                start = time.time()  # ✅ NEW
                result = summarize_text(text_input)
                end = time.time()  # ✅ NEW

                summary = result.get("summary", "")
                original_words = result.get("original_words", "")
                summary_words = result.get("summary_words", "")
                compression = result.get("compression", "")
                keywords = result.get("keywords", [])
                score = result.get("score", 0)
                coverage = result.get("coverage", {})  # ✅ NEW

                st.markdown("### Summary")
                st.markdown(
                    f"<div class='summary-box'>{summary}</div>",
                    unsafe_allow_html=True
                )

                st.download_button(
                    label="Download Summary",
                    data=summary,
                    file_name="summary.txt",
                    mime="text/plain"
                )

                st.markdown("### Analysis")

                col1, col2, col3 = st.columns(3)
                col1.metric("Original Words", original_words)
                col2.metric("Summary Words", summary_words)
                col3.metric("Compression %", compression)

                st.metric("Compliance Score", f"{score}/100")

                # Risk Level
                if score < 40:
                    st.error("High Risk: Low compliance coverage")
                elif score < 70:
                    st.warning("Moderate Risk: Partial compliance")
                else:
                    st.success("Low Risk: Good compliance coverage")

                # ✅ Processing Time
                st.write(f"Processing Time: {round(end-start, 2)} seconds")

                # ✅ Coverage
                st.markdown("### Compliance Coverage")
                for section, status in coverage.items():
                    if status:
                        st.success(f"{section}: Covered")
                    else:
                        st.error(f"{section}: Missing")

                # Keywords
                st.markdown("### Keywords")
                st.markdown(
                    " ".join([
                        f"<span class='keyword-badge'>{k}</span>"
                        for k in keywords
                    ]),
                    unsafe_allow_html=True
                )


# -------------------- TAB 2 --------------------
with tab2:
    uploaded_file = st.file_uploader("Upload a text file", type=["txt"], key="txt_upload")

    if uploaded_file is not None:
        st.success(f"Uploaded: {uploaded_file.name}")

        file_text = uploaded_file.read().decode("utf-8")

        if st.button("Generate Summary", key="txt_btn"):
            with st.spinner("Analyzing document..."):

                start = time.time()  # ✅ NEW
                result = summarize_text(file_text)
                end = time.time()  # ✅ NEW

                summary = result.get("summary", "")
                original_words = result.get("original_words", "")
                summary_words = result.get("summary_words", "")
                compression = result.get("compression", "")
                keywords = result.get("keywords", [])
                score = result.get("score", 0)
                coverage = result.get("coverage", {})  # ✅ NEW

                st.markdown("### Summary")
                st.markdown(
                    f"<div class='summary-box'>{summary}</div>",
                    unsafe_allow_html=True
                )

                st.download_button(
                    label="Download Summary",
                    data=summary,
                    file_name="summary.txt",
                    mime="text/plain"
                )

                st.markdown("### Analysis")

                col1, col2, col3 = st.columns(3)
                col1.metric("Original Words", original_words)
                col2.metric("Summary Words", summary_words)
                col3.metric("Compression %", compression)

                st.metric("Compliance Score", f"{score}/100")

                if score < 40:
                    st.error("High Risk: Low compliance coverage")
                elif score < 70:
                    st.warning("Moderate Risk: Partial compliance")
                else:
                    st.success("Low Risk: Good compliance coverage")

                # ✅ Processing Time
                st.write(f"Processing Time: {round(end-start, 2)} seconds")

                # ✅ Coverage
                st.markdown("### Compliance Coverage")
                for section, status in coverage.items():
                    if status:
                        st.success(f"{section}: Covered")
                    else:
                        st.error(f"{section}: Missing")

                st.markdown("### Keywords")
                st.markdown(
                    " ".join([
                        f"<span class='keyword-badge'>{k}</span>"
                        for k in keywords
                    ]),
                    unsafe_allow_html=True
                )


# -------------------- TAB 3 --------------------
with tab3:
    uploaded_pdf = st.file_uploader("Upload a PDF file", type=["pdf"], key="pdf_upload")

    if uploaded_pdf is not None:
        st.success(f"Uploaded: {uploaded_pdf.name}")

        pdf_reader = PyPDF2.PdfReader(uploaded_pdf)

        pdf_text = ""
        for page in pdf_reader.pages:
            pdf_text += page.extract_text()

        if st.button("Generate Summary", key="pdf_btn"):
            with st.spinner("Analyzing document..."):

                start = time.time()  # ✅ NEW
                result = summarize_text(pdf_text)
                end = time.time()  # ✅ NEW

                summary = result.get("summary", "")
                original_words = result.get("original_words", "")
                summary_words = result.get("summary_words", "")
                compression = result.get("compression", "")
                keywords = result.get("keywords", [])
                score = result.get("score", 0)
                coverage = result.get("coverage", {})  # ✅ NEW

                st.markdown("### Summary")
                st.markdown(
                    f"<div class='summary-box'>{summary}</div>",
                    unsafe_allow_html=True
                )

                st.download_button(
                    label="Download Summary",
                    data=summary,
                    file_name="summary.txt",
                    mime="text/plain"
                )

                st.markdown("### Analysis")

                col1, col2, col3 = st.columns(3)
                col1.metric("Original Words", original_words)
                col2.metric("Summary Words", summary_words)
                col3.metric("Compression %", compression)

                st.metric("Compliance Score", f"{score}/100")

                if score < 40:
                    st.error("High Risk: Low compliance coverage")
                elif score < 70:
                    st.warning("Moderate Risk: Partial compliance")
                else:
                    st.success("Low Risk: Good compliance coverage")

                # ✅ Processing Time
                st.write(f"Processing Time: {round(end-start, 2)} seconds")

                # ✅ Coverage
                st.markdown("### Compliance Coverage")
                for section, status in coverage.items():
                    if status:
                        st.success(f"{section}: Covered")
                    else:
                        st.error(f"{section}: Missing")

                st.markdown("### Keywords")
                st.markdown(
                    " ".join([
                        f"<span class='keyword-badge'>{k}</span>"
                        for k in keywords
                    ]),
                    unsafe_allow_html=True
                )