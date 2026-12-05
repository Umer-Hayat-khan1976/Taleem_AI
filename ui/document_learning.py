import streamlit as st
from database.db_manager import save_activity
from ui.components import render_header


def render_document_learning(extract_document_text, run_workflow):
    render_header("Document Learning", "Upload your study material and turn it into explanations, notes, or practice questions.")
    uploaded = st.file_uploader("Upload a learning document", type=["pdf", "docx", "txt", "csv"])
    if uploaded:
        try:
            content = extract_document_text(uploaded)
            st.success(f"Text extracted from {uploaded.name}.")
            with st.expander("Preview extracted content", expanded=False):
                st.text_area("Extracted text", content[:12000], height=240, disabled=True)
            action = st.selectbox("What should TaleemAI do with this document?",
                                  ["Summarize the material", "Explain difficult concepts", "Create revision notes", "Generate practice MCQs"])
            if st.button("Process document", type="primary", use_container_width=True):
                request = (
                    f"Use the supplied document as the primary source. Task: {action}. "
                    "Stay grounded in the extracted content. If the document does not contain "
                    "an answer, say so rather than filling the gap with invented source details."
                )
                with st.spinner("The academic team is processing your document..."):
                    try:
                        result = run_workflow(request, document_context=content)
                        st.session_state.document_result = result
                        save_activity("Document learning", uploaded.name)
                    except Exception as exc:
                        st.error(f"Document workflow failed: {exc}")
            if st.session_state.get("document_result"):
                st.markdown('<div class="result-box">', unsafe_allow_html=True)
                st.markdown(st.session_state.document_result)
                st.markdown("</div>", unsafe_allow_html=True)
        except Exception as exc:
            st.error(f"Document processing failed: {exc}")
