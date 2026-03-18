import streamlit as st
from rag_pipeline import retrieve, generate_answer

st.set_page_config(page_title="RAG Search", layout="wide")

st.title("📚 RAG-based Web Search")
query = st.text_input("🔍 Enter your question")

if query:
    with st.spinner("Retrieving relevant content..."):
        matches = retrieve(query)
    
    if matches:
        st.subheader("📄 Retrieved Contexts")
        for i, match in enumerate(matches):
            st.markdown(f"**{i+1}. URL:** {match['metadata']['url']}")
            st.markdown(f"*Snippet:* {match['metadata']['text'][:300]}...")
            st.markdown("---")
        
        with st.spinner("🧠 Generating answer..."):
            answer = generate_answer(query, matches)
        st.success("Answer:")
        st.markdown(f"### {answer}")
    else:
        st.warning("No matches found.")
