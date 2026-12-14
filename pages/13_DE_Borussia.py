import streamlit as st
from dashboard_utils import render_dashboard

st.set_page_config(page_title="DE Borussia", layout="wide")

render_dashboard(
    page_name="DE Borussia",
    sheet_key='1wgm1P-N4ZHp94m_sncl_XqRf3SQDc-zKQoJzmM-bCe4',
    plan_tab='Spots Plan Nov',
    # Nov 表头下方直接是数据，没有 Sep 表中的星期行。
    plan_type='standard_no_weekday',
    # 统一历史素材名称
    raw_name_mappings={
        'Creative Sub': {
            'Interview with Timo': 'Interview 1/2/3 with Timo (Reel)'
        },
    },
    name_mappings={
        'Channel': {
            'otto': 'Otto',
            'Amazon': 'AMZ',
        },
        'Creative Sub': {
            'Hero Film 90s': 'Hero Film',
            'Highlight Video 90s': 'Highlight Video',
            'Player Posts carrousel Timo & FZD': 'Player Posts carrousel',
        },
    },
    extra_join_keys=['Channel'],
)
