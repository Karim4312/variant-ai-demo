import streamlit as st

st.title("VariantAI Demo")
st.write("The app is running successfully.")

uploaded = st.file_uploader("Upload a VCF file", type=["vcf"])

if uploaded:
    st.success("VCF received.")
    st.write(uploaded.name)
