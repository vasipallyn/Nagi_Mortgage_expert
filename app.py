import streamlit as st
from src.ingest.ingest import ingest_data
import warnings
warnings.filterwarnings("ignore")
def main():
    st.set_page_config(page_title="Bhoomi AI Mortgage Assistant", page_icon=":house:",layout="wide")
    st.title("Bhoomi AI Mortgage Assistant :house:")

    if st.button("Ingest Data"):
        with st.spinner("Ingesting data..."):
            ingest_data()
        st.success("Data ingested successfully")


if __name__=="__main__":
    main()
