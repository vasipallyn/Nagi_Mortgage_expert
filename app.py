import streamlit as st
from src.ingest.ingest import ingest_data
from src.expert.answer import answer_question
import warnings
warnings.filterwarnings("ignore")
def main():
    st.set_page_config(page_title="Bhoomi AI Mortgage Assistant", page_icon=":house:",layout="wide")
    st.title("Bhoomi AI Mortgage Assistant :house:")

    if st.button("Ingest Data"):
        with st.spinner("Ingesting data..."):
            ingest_data()
        st.success("Data ingested successfully")

    question = st.text_input("Enter your question:")
    if question:
        with st.spinner("Fetching answer..."):
            answer, context = answer_question(question)
        st.subheader("Answer:")
        st.write(answer)
        with st.expander("Context Used:"):
            for doc in context:
                st.markdown(f"**Source:** {doc.metadata.get('source','Unknown')}")
                st.markdown(doc.page_content)
                st.markdown("---")


if __name__=="__main__":
    main()
