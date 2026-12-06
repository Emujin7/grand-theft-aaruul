import os
import streamlit as st
import streamlit.components.v1 as components
st.set_page_config(page_title='Garbage Theft Auto VI: Grand Theft Aaruul',layout='wide')
st.markdown('<style>.block-container{padding:0.2rem 0.4rem;max-width:100%;}header,footer{visibility:hidden}</style>',unsafe_allow_html=True)
st.markdown("""
<style>
iframe {
    height: calc(100dvh - 24px) !important;
}
.block-container {
    padding: 0.2rem !important;
}
</style>
""", unsafe_allow_html=True)
components.iframe(os.getenv('GERO_SERVER_URL','https://grand-theft-aaruul.onrender.com'),height=850,scrolling=True)
