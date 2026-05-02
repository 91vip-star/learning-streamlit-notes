import streamlit as st

st.set_page_config(
    page_title="朕的第一个APP",
    page_icon="💣",
    layout="centered",
    initial_sidebar_state="collapsed",
    menu_items={
        'Get Help': 'https://www.NB.com/help',
        'Report a bug': "https://www.NB.com/bug",
        'About': "# 盗的没木"
    }
)
st.title("朕的第一个APP")
st.write("这是一个简单的APP，用于展示学习Streamlit的基本功能。")
st.sidebar.title("我的项目")
st.sidebar.write("首页")
st.sidebar.write("关于")
st.button("💣")