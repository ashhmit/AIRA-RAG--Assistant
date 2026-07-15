import streamlit as st


def load_theme():
    st.markdown("""
    <style>

    .stApp{
        background:#0f172a;
        color:white;
    }

    section[data-testid="stSidebar"]{
        background:#111827;
    }

    .main-title{
        text-align:center;
        font-size:42px;
        font-weight:700;
        margin-top:20px;

        background:linear-gradient(
            90deg,
            #38bdf8,
            #6366f1,
            #8b5cf6
        );

        -webkit-background-clip:text;
        color:transparent;
    }

    .subtitle{

        text-align:center;

        color:#94a3b8;

        font-size:18px;

        margin-bottom:40px;

    }

    div[data-testid="stChatMessage"]{

        border-radius:18px;

        padding:18px;

        margin-bottom:15px;

    }

    </style>
    """,unsafe_allow_html=True) 