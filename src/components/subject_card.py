import streamlit as st

def subject_card(name, code, section, stats=None, footer_callback=None):
    html = (
        f'<div style="background:white; border-left:8px solid #EB459E; padding:25px; border-radius:20px; border:1px solid black; margin-bottom:20px;">'
        f'<h3 style="margin:0; color:#1e293b; font-size:1.5rem; font-weight:700;">{name}</h3>'
        f'<p style="color:#64748b; margin:10px 0; font-weight:600;">Code : '
        f'<span style="background:#E0E3FF; color:#5865F2; padding:2px 8px; border-radius:5px; font-weight:700;">{code}</span>'
        f' | Section : <span style="font-weight:700; color:#334155;">{section}</span></p>'
    )

    if stats:
        html += '<div style="display:flex; gap:8px; flex-wrap:wrap;">'
        for icon, label, value in stats:
            html += (
                f'<div style="background:#FCE7F3; padding:5px 12px; border-radius:12px; font-size:0.9rem; font-weight:600; color:#0f172a;">'
                f'<span style="color:#0f172a;">{icon} <b style="color:#0f172a;">{value}</b> {label}</span>'
                f'</div>'
            )
        html += '</div>'

    html += '</div>'

    st.markdown(html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()