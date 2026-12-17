
import streamlit as st
from pypdf import PdfReader
from chatbot import get_response, get_response_stream
from rag import store_pdf, retrieve_notes

# Page settings
st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="🎓"
)

st.title("🎓 AI Engineering Study Assistant")
st.write("Upload your study notes and ask questions!")

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "uploaded_name" not in st.session_state:
    st.session_state.uploaded_name = None

if "pdf_text" not in st.session_state:
    st.session_state.pdf_text = ""

# PDF upload
uploaded_file = st.file_uploader(
    "Upload your study notes (PDF)",
    type=["pdf"]
)

if uploaded_file is not None:

    if st.session_state.uploaded_name != uploaded_file.name:

        with st.spinner("Reading and processing PDF..."):

            reader = PdfReader(uploaded_file)
            pdf_text = ""

            for page in reader.pages:
                text = page.extract_text()

                if text:
                    pdf_text += text + "\n"

            if pdf_text.strip():

                try:
                    number = store_pdf(pdf_text)

                    st.session_state.pdf_text = pdf_text
                    st.session_state.uploaded_name = uploaded_file.name
                    st.session_state.messages = []

                    st.success(
                        f"PDF processed successfully! {number} chunks stored."
                    )

                except Exception as error:
                    st.error(f"PDF processing failed: {error}")

            else:
                st.error("No readable text found in this PDF.")


# Summarize entire PDF
if st.session_state.pdf_text:

    if st.button("📚 Summarize Entire PDF"):

        text = st.session_state.pdf_text

        batch_size = 5000

        batches = [
            text[i:i + batch_size]
            for i in range(0, len(text), batch_size)
        ]

        summaries = []

        progress = st.progress(0)

        with st.spinner("Preparing your complete summary..."):

            try:

                for i, batch in enumerate(batches):

                    prompt = f"""
                    Summarize this part of the study PDF.

                    Use simple English.
                    Include important definitions, topics,
                    examples, formulas and key points.
                    Do not add information that is not in the notes.

                    PDF CONTENT:
                    {batch}
                    """

                    summary = get_response(prompt, [])
                    summaries.append(summary)

                    progress.progress((i + 1) / len(batches))

                final_prompt = f"""
                Create one complete and organized summary
                of this study PDF using the summaries below.

                Use simple English and clear headings.
                Include all important topics, definitions,
                examples and formulas.
                Do not repeat information.

                SUMMARIES:
                {' '.join(summaries)}
                """

                final_summary = get_response(final_prompt, [])

                st.subheader("📖 Complete PDF Summary")
                st.write(final_summary)

            except Exception as error:
                st.error(f"Summary failed: {error}")


# Display previous chat messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])


# Chat input
question = st.chat_input("Ask something about your notes...")


if question:

    st.chat_message("user").write(question)

    history = st.session_state.messages.copy()

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("assistant"):

        try:

            with st.spinner("Searching your notes..."):

                if st.session_state.pdf_text:

                    relevant_chunks = retrieve_notes(question)

                    context = "\n\n".join(relevant_chunks)

                    prompt = f"""
                    Answer using the retrieved study notes.
                    Explain in simple English.
                    If the answer is not in the notes,
                    clearly say that.

                    STUDY NOTES:
                    {context}

                    QUESTION:
                    {question}
                    """

                else:
                    prompt = question

            # Stream the answer gradually
            answer = st.write_stream(
                get_response_stream(prompt, history)
            )

            # Save answer in chat history
            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as error:
            st.error(f"Something went wrong: {error}")
