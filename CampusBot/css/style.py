import streamlit as st

def apply_custom_css(dark_mode: bool):
    if dark_mode:
        # Palet Mode Gelap: Biru Tua (Deep Navy)
        theme = {
            "app_bg": "linear-gradient(180deg, #061224 0%, #0a192f 100%)",
            "sidebar_bg": "#081529",
            "sidebar_border": "#172a46",
            "card_bg": "#0f223d",
            "card_border": "#1d3557",
            "hero_bg": "linear-gradient(135deg, #0f2442 0%, #16335b 100%)",
            "hero_border": "#23487a",
            "text_main": "#e6f1ff",
            "text_muted": "#8892b0",
            "accent_gradient": "linear-gradient(135deg, #0284c7, #38bdf8)",
            "btn_sec_bg": "#112645",
            "btn_sec_text": "#bae6fd",
            "btn_sec_border": "#1e3a5f",
            "btn_sec_hover_bg": "#18335c",
            "btn_sec_hover_border": "#38bdf8",
            "chat_bg": "#0f223d",
            "chat_border": "#1d3557",
            "input_bg": "#0f223d",
        }
    else:
        # Palet Mode Cerah: Biru Terang (Bright Sky Blue)
        theme = {
            "app_bg": "linear-gradient(180deg, #e0f2fe 0%, #f0f9ff 100%)",
            "sidebar_bg": "#e6f4fe",
            "sidebar_border": "#bae6fd",
            "card_bg": "#ffffff",
            "card_border": "#bae6fd",
            "hero_bg": "linear-gradient(135deg, #bae6fd 0%, #e0f2fe 100%)",
            "hero_border": "#7dd3fc",
            "text_main": "#0c4a6e",
            "text_muted": "#0369a1",
            "accent_gradient": "linear-gradient(135deg, #0284c7, #0ea5e9)",
            "btn_sec_bg": "#ffffff",
            "btn_sec_text": "#0369a1",
            "btn_sec_border": "#7dd3fc",
            "btn_sec_hover_bg": "#e0f2fe",
            "btn_sec_hover_border": "#0284c7",
            "chat_bg": "#ffffff",
            "chat_border": "#bae6fd",
            "input_bg": "#ffffff",
        }

    st.markdown(f"""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
        html, body, [class*="css"] {{ font-family: 'Inter', sans-serif; }}
        
        .stApp {{ background: {theme['app_bg']}; color: {theme['text_main']}; }}
        header[data-testid="stHeader"] {{ background: transparent !important; }}

        .stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp label, .stApp span, .stApp li {{
            color: {theme['text_main']};
        }}
        [data-testid="stCaptionContainer"] p {{ color: {theme['text_muted']} !important; }}

        [data-testid="stSidebar"] {{
            background: {theme['sidebar_bg']};
            border-right: 1px solid {theme['sidebar_border']};
        }}
        [data-testid="stSidebar"] > div {{ padding-top: 1.4rem; }}
        [data-testid="stSidebar"] p, [data-testid="stSidebar"] label, [data-testid="stSidebar"] span {{
            color: {theme['text_main']};
        }}

        .brand {{
            display:flex; align-items:center; gap:12px; padding: 4px 2px 16px;
            border-bottom:1px solid {theme['sidebar_border']}; margin-bottom:16px;
        }}
        .brand-icon {{
            width:44px; height:44px; border-radius:14px; display:flex; align-items:center;
            justify-content:center; background:{theme['accent_gradient']};
            color:white !important; font-size:23px;
            box-shadow: 0 6px 16px rgba(2, 132, 199, 0.3);
        }}
        .brand-name {{ font-size:21px; font-weight:800; color:{theme['text_main']}; }}
        .small-muted {{ color:{theme['text_muted']}; font-size:12px; font-weight:700; letter-spacing:.08em; }}

        .hero {{
            background:{theme['hero_bg']};
            border:1px solid {theme['hero_border']}; border-radius:24px; padding:32px 28px;
            text-align:center; margin-bottom:20px;
            box-shadow: 0 10px 30px rgba(2, 132, 199, 0.08);
        }}
        .hero-icon {{
            width:68px; height:68px; border-radius:22px; display:flex; align-items:center;
            justify-content:center; margin:0 auto 14px; color:white !important; font-size:32px;
            background:{theme['accent_gradient']};
            box-shadow:0 10px 24px rgba(2, 132, 199, 0.35);
        }}
        .hero h1 {{ color:{theme['text_main']} !important; font-size:27px; margin:0 0 8px; font-weight:800; }}
        .hero p {{ color:{theme['text_muted']} !important; margin:0; font-size:14.5px; }}

        .info-card {{
            background:{theme['card_bg']}; border:1px solid {theme['card_border']}; border-radius:18px;
            padding:18px 20px; min-height:110px;
            box-shadow: 0 4px 14px rgba(2, 132, 199, 0.06);
            transition: transform 0.2s ease;
        }}
        .info-card:hover {{ transform: translateY(-2px); }}
        .info-label {{ color:{theme['text_muted']}; font-size:12px; font-weight:700; text-transform:uppercase; }}
        .info-value {{ color:{theme['text_main']}; font-size:23px; font-weight:800; margin-top:7px; }}

        div[data-testid="stChatMessage"] {{
            background:{theme['chat_bg']}; border:1px solid {theme['chat_border']}; border-radius:18px;
            padding:14px 18px; margin-bottom:12px;
            box-shadow: 0 4px 12px rgba(2, 132, 199, 0.05);
        }}

        /* Modern Buttons */
        .stButton > button[kind="primary"] {{
            background: {theme['accent_gradient']} !important;
            color: #ffffff !important; border: none !important; border-radius: 14px !important;
            font-weight: 700 !important; letter-spacing: 0.02em; min-height: 46px !important;
            box-shadow: 0 6px 18px rgba(2, 132, 199, 0.35) !important;
            transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1) !important;
        }}
        .stButton > button[kind="primary"] p {{ color: #ffffff !important; }}
        .stButton > button[kind="primary"]:hover {{
            transform: translateY(-2px) !important;
            box-shadow: 0 10px 24px rgba(14, 165, 233, 0.5) !important;
            filter: brightness(1.08);
        }}
        .stButton > button[kind="primary"]:active {{ transform: translateY(0px) scale(0.98) !important; }}

        .stButton > button[kind="secondary"] {{
            background: {theme['btn_sec_bg']} !important; color: {theme['btn_sec_text']} !important;
            border: 1.5px solid {theme['btn_sec_border']} !important; border-radius: 14px !important;
            font-weight: 600 !important; min-height: 46px !important;
            box-shadow: 0 4px 12px rgba(2, 132, 199, 0.08) !important;
            transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1) !important;
        }}
        .stButton > button[kind="secondary"] p {{ color: {theme['btn_sec_text']} !important; }}
        .stButton > button[kind="secondary"]:hover {{
            background: {theme['btn_sec_hover_bg']} !important;
            border-color: {theme['btn_sec_hover_border']} !important;
            transform: translateY(-2px) !important;
            box-shadow: 0 8px 20px rgba(2, 132, 199, 0.18) !important;
        }}
        .stButton > button[kind="secondary"]:active {{ transform: translateY(0px) scale(0.98) !important; }}

        div[data-testid="stChatInput"] textarea {{
            border-radius: 16px !important; background-color: {theme['input_bg']} !important;
            color: {theme['text_main']} !important; border: 1.5px solid {theme['card_border']} !important;
        }}
        div[data-testid="stChatInput"] textarea:focus {{
            border-color: #0ea5e9 !important; box-shadow: 0 0 0 2px rgba(14, 165, 233, 0.25) !important;
        }}

        .footer {{ color:{theme['text_muted']}; font-size:12px; text-align:center; padding:24px 0 10px; }}
    </style>
    """, unsafe_allow_html=True)
