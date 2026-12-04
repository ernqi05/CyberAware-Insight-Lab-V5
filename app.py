"""CyberAware V5 – space-efficient MCQ-style research demonstration.
The actual 2023 YRBS CatBoost model is shipped with this application.
All scenario answers are fictional; not suitable for student screening.
"""
from __future__ import annotations
from pathlib import Path
import html
import base64
import math
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from PIL import Image

from design_system import CSS, header
from ca_engine import (
    METADATA, METRICS, PREDICTORS, PRESETS, QUESTION_LABELS,
    THRESHOLD, get_model, predict_and_explain,
)

ROOT = Path(__file__).resolve().parent
st.set_page_config(
    page_title='CyberAware V5 | Insight Lab',
    page_icon=Image.open(ROOT / 'assets' / 'cyberaware_mark.png'),
    layout='wide',
    initial_sidebar_state='collapsed',
)
st.markdown(CSS, unsafe_allow_html=True)
st.markdown('''<style>
/* V5 compact, quick-scan design. Keep original monochrome brand art. */
/* V5.5: Restore true responsive desktop width (V5.4 inadvertently capped it at 1080px). */
[data-testid="stMainBlockContainer"]{
 width:100%!important;
 max-width:1820px!important;
 padding:clamp(.65rem,1.5vh,1rem) clamp(16px,2.65vw,46px) 2.8rem!important;
 box-sizing:border-box!important;
}
[data-testid="stAppViewContainer"]{overflow-x:clip!important}
@media(max-width:920px){[data-testid="stMainBlockContainer"]{padding:1rem 18px 2.5rem!important}}
@media(max-width:600px){[data-testid="stMainBlockContainer"]{padding:.75rem 13px 2rem!important}}
/* The same original brand asset now anchors a true research landing page. */
/* V5.6 horizontal homepage: spacious two-column desktop composition */
.ca-home-left{
  min-height:300px;display:flex;flex-direction:column;justify-content:center;
  align-items:center;gap:0;padding:27px 28px 27px 12px;
  border-right:1px solid #E2E5E9;text-align:center;
}
.ca-home-brand-combo{display:flex;align-items:center;justify-content:center;gap:18px;flex-wrap:nowrap;width:100%;max-width:620px;margin:0 auto 10px}
.ca-home-mark{width:min(17vw,106px);min-width:72px;max-width:106px;height:auto;display:block;flex:0 0 auto;image-rendering:auto}
.ca-home-wordmark{display:flex;flex-direction:column;align-items:flex-start;text-align:left;min-width:0}
.ca-home-name{font-size:clamp(2.05rem,4vw,3.65rem);line-height:1.0;letter-spacing:-.055em;font-weight:800;color:#13181D;white-space:nowrap}
.ca-home-name .aware{font-family:Georgia, 'Times New Roman', serif;font-style:italic;font-weight:700;letter-spacing:-.03em;margin-left:.04em}
.ca-home-tagline{font-size:.72rem;text-transform:uppercase;letter-spacing:.23em;font-weight:760;color:#6D7680;margin-top:10px;white-space:nowrap}
.ca-home-logo-under{font-size:.68rem;text-transform:uppercase;letter-spacing:.19em;font-weight:780;color:#68717D;margin:10px auto 0}
.ca-home-logo-sub{font-size:.81rem;color:#6B7480;line-height:1.6;margin:11px auto 0;max-width:500px}
.ca-home-right{padding:25px 11px 10px 17px;max-width:685px}
.ca-home-eyebrow{font-size:.73rem;letter-spacing:.16em;font-weight:760;text-transform:uppercase;color:#69737E;margin:0 0 17px}
.ca-home-title{font-size:clamp(2.05rem,3.25vw,3.30rem);line-height:1.13;letter-spacing:-.05em;color:#19232D;font-weight:760;margin:0 0 16px}
.ca-home-description{font-size:clamp(.94rem,1.12vw,1.07rem);line-height:1.72;color:#54606C;margin:0 0 18px;max-width:650px}
.ca-home-method{font-size:.78rem;color:#64717D;line-height:1.5;margin:0 0 17px;font-weight:550}
.ca-home-action-grid [data-testid="stButton"] button{min-height:49px;text-align:center!important}
.ca-home-action-grid [data-testid="stButton"] button :is(p,span,div){text-align:center!important}
.ca-home-after{font-size:.77rem;color:#737C86;line-height:1.55;margin:8px 0 4px}
.ca-home-divider{height:1px;background:#E3E6E9;margin:17px 0 17px}
.ca-home-steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;padding:1px 0 10px}
.ca-home-step{min-width:0;border-left:2px solid #D6DCE1;padding:2px 14px 5px}
.ca-home-step-index{font-size:.69rem;font-weight:760;letter-spacing:.11em;color:#7A828B}
.ca-home-step-title{font-size:.95rem;color:#252C34;font-weight:745;margin-top:6px}
.ca-home-step-copy{font-size:.79rem;color:#68717B;line-height:1.51;margin-top:4px;max-width:370px}
.ca-home-purpose{font-size:.76rem;line-height:1.5;color:#6D7580;margin:9px 0 0}
@media(min-width:1040px) and (max-height:820px){
 .ca-home-left{min-height:268px;padding-top:13px;padding-bottom:13px}
 .ca-home-right{padding-top:14px;padding-bottom:3px}
 .ca-home-title{font-size:clamp(2.05rem,2.9vw,2.9rem);margin-bottom:12px}
 .ca-home-description{line-height:1.59;margin-bottom:12px}
 .ca-home-eyebrow{margin-bottom:10px}
 .ca-home-method{margin-bottom:12px}
 .ca-home-divider{margin-top:11px;margin-bottom:11px}
 .ca-home-name{font-size:clamp(2rem,3.2vw,3.2rem)}
 .ca-home-tagline{margin-top:8px}
}
@media(max-width:860px){
 .ca-home-left{border-right:0;border-bottom:1px solid #E3E6E9;min-height:0;padding:24px 10px 18px}
 .ca-home-brand-combo{gap:15px;max-width:560px;margin-bottom:6px}
 .ca-home-mark{width:min(21vw,92px);min-width:66px;max-width:92px}
 .ca-home-name{font-size:clamp(1.9rem,6vw,3rem)}
 .ca-home-tagline{font-size:.68rem;letter-spacing:.18em;margin-top:8px}
 .ca-home-right{padding:22px 7px 3px;margin:0 auto;max-width:680px}
 .ca-home-title{font-size:clamp(1.95rem,5.3vw,2.6rem)}
 .ca-home-steps{grid-template-columns:1fr;gap:10px}
 .ca-home-step{padding:3px 10px 6px}
 .ca-home-purpose{margin-top:10px}
}
@media(max-width:600px){
 .ca-home-left{padding:18px 8px 16px}
 .ca-home-right{padding:14px 3px 3px}
 .ca-home-brand-combo{gap:12px;align-items:center;justify-content:center;flex-wrap:nowrap}
 .ca-home-mark{width:64px;min-width:64px;max-width:64px}
 .ca-home-wordmark{align-items:flex-start}
 .ca-home-name{font-size:clamp(1.65rem,7vw,2.2rem)}
 .ca-home-tagline{font-size:.60rem;letter-spacing:.16em;margin-top:6px}
 .ca-home-title{font-size:clamp(1.88rem,7.2vw,2.45rem)}
 .ca-home-method{font-size:.73rem}
 .ca-home-description{font-size:.95rem;line-height:1.6}
}

/* V5.8: Original shield shown with safe whitespace; wordmark is native crisp text.
   The prior 271x57 raster lockup was compressed in the top header and looked cut. */
.ca-header{padding:13px 0 17px!important;min-height:85px;box-sizing:border-box;overflow:visible!important}
.ca-header-brand{gap:0!important;align-items:center!important;min-width:0;overflow:visible!important}
.ca-header-mark-box{flex:0 0 60px;width:60px;height:62px;padding:6px 7px;display:flex;align-items:center;justify-content:center;box-sizing:border-box;overflow:visible}
.ca-header-mark-box img.ca-header-mark{width:100%!important;height:100%!important;max-width:none!important;object-fit:contain!important;display:block;flex-shrink:0}
.ca-header-wordmark{display:flex;flex-direction:column;justify-content:center;margin-left:6px;flex-shrink:0;white-space:nowrap;min-width:0;padding:4px 0}
.ca-header-name{font-family:Arial,Helvetica,sans-serif;font-size:27px;font-weight:800;letter-spacing:-.053em;line-height:1.10;color:#11171D;white-space:nowrap}
.ca-header-aware{font-family:Georgia,'Times New Roman',serif;font-weight:700;font-style:italic;letter-spacing:-.048em;padding-left:1px}
.ca-header-tagline{font-family:Arial,Helvetica,sans-serif;font-size:8px;line-height:1.45;font-weight:730;letter-spacing:.11em;color:#66717B;margin-top:4px;white-space:nowrap}
.ca-header-brand .ca-brand-sub{margin-left:22px;padding-left:19px;flex-shrink:0}
@media(max-width:980px){.ca-header-right{display:none}}
@media(max-width:640px){
 .ca-header{padding:10px 0 14px!important;min-height:69px}
 .ca-header-mark-box{flex-basis:51px;width:51px;height:54px;padding:6px}
 .ca-header-wordmark{margin-left:4px}
 .ca-header-name{font-size:23px}
 .ca-header-tagline{font-size:7px;letter-spacing:.07em}
 .ca-header-brand .ca-brand-sub{margin-left:16px;padding-left:12px;min-height:32px}
 .ca-header-brand .ca-brand-sub b{font-size:.70rem}
 .ca-header-brand .ca-brand-sub span{font-size:.50rem}
}
@media(max-width:440px){
 .ca-header-brand .ca-brand-sub{display:none}
 .ca-header-name{font-size:23px}
 .ca-header-tagline{font-size:7px}
}

.ca-intro{max-width:690px;margin:0 0 12px!important;color:#5B626A;font-size:.94rem;line-height:1.60}
.ca-v5-kicker{font-size:.72rem;letter-spacing:.13em;text-transform:uppercase;color:#69717B;font-weight:750;margin:14px 0 7px}
.ca-v5-hero{font-size:clamp(2rem,3.8vw,3.15rem);letter-spacing:-.052em;font-weight:740;line-height:1.10;margin:6px 0 18px;color:#1C2024}
.ca-v5-rule{height:1px;background:#E2E4E7;margin:16px 0}
.ca-v5-question{font-size:clamp(1.18rem,2vw,1.65rem);font-weight:710;letter-spacing:-.025em;line-height:1.4;margin:16px 0 13px;color:#20252A}
.ca-v5-eyebrow{font-size:.71rem;text-transform:uppercase;letter-spacing:.09em;color:#65707B;font-weight:730}
.ca-v5-slim{font-size:.82rem;color:#69717A;line-height:1.55}
.ca-v5-note{padding:10px 13px;background:#F7F8F9;border-left:2px solid #A4ABB3;margin:12px 0;font-size:.82rem;color:#47505A;line-height:1.55}
.ca-v5-panel{padding:15px 18px;border:1px solid #E0E2E5;background:#FAFBFC;border-radius:5px}
.ca-v5-number{font-size:2.25rem;letter-spacing:-.05em;font-weight:735;color:#1F252B;line-height:1.13}
.ca-v5-caption{font-size:.78rem;color:#68707A;margin-top:6px}
.ca-v5-tag{display:inline-block;padding:4px 8px;margin:2px 3px 2px 0;border:1px solid #E1E4E8;border-radius:3px;color:#626A73;font-size:.72rem}
.ca-v5-footer{border-top:1px solid #E5E7E9;margin-top:30px;padding:12px 0 3px;color:#79808A;font-size:.72rem;line-height:1.55}
/* Support contacts: compact cards, in the established neutral palette. */
.ca-v5-support-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:12px 0 14px}
.ca-v5-support-card{padding:15px 17px;border:1px solid #E0E2E5;background:#FAFBFC;border-radius:5px;min-width:0}
.ca-v5-support-title{font-size:.94rem;font-weight:740;color:#242A31;margin:0 0 6px}
.ca-v5-support-desc{font-size:.80rem;line-height:1.46;color:#5B6570;margin:0 0 8px}
.ca-v5-support-contact{font-size:1.12rem;font-weight:750;letter-spacing:-.015em;line-height:1.4;color:#252B31;margin:0 0 4px}
.ca-v5-support-contact a{color:#252B31!important;text-decoration:none!important}
.ca-v5-support-meta{font-size:.73rem;color:#727A83;line-height:1.45;margin:0 0 6px}
.ca-v5-support-link{font-size:.79rem;font-weight:650;margin:5px 0 0}
.ca-v5-support-link a{color:#315475!important;text-decoration:underline;text-underline-offset:2px}
.ca-v5-author{font-size:.85rem;color:#5B626B;margin:10px 0 4px}
.ca-v5-author b{color:#20252A}
@media(max-width:700px){.ca-v5-support-grid{grid-template-columns:1fr}}

.ca-v5-disclaimer{border:1px solid #DADDE0;background:#F8F9FA;padding:18px 19px;border-radius:4px;line-height:1.60;color:#3F4851;font-size:.85rem;margin:14px 0}
.ca-v5-disclaimer b{color:#1F252B}
/* V5.4: Prediction-result clarity only. No changes to original navigation or survey. */
.ca-result-main{border:1px solid #DADFE4;background:#FAFBFC;padding:22px 24px 21px;border-radius:6px;margin:5px 0 14px}
.ca-result-kicker{font-size:.76rem;font-weight:750;color:#56616D;letter-spacing:.075em;text-transform:uppercase}
.ca-result-figure{font-size:clamp(3.15rem,7vw,4.8rem);line-height:1.08;letter-spacing:-.07em;font-weight:770;color:#18222C;margin:10px 0 5px}
.ca-result-caption{font-size:.89rem;color:#565F68;line-height:1.55}
.ca-result-meaning{font-size:1rem;line-height:1.63;color:#303944;margin:16px 0 5px;max-width:790px}
.ca-result-meaning b{color:#18222C}
.ca-result-note{margin:8px 0 19px;color:#69727C;font-size:.81rem;line-height:1.55}
.ca-result-section{font-size:1.2rem;letter-spacing:-.026em;font-weight:730;color:#222830;margin:14px 0 6px}
.ca-result-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin:12px 0 12px}
.ca-result-factor-panel{background:white;border:1px solid #E0E4E8;border-radius:5px;padding:17px 18px;min-width:0}
.ca-result-factor-h{font-size:.84rem;font-weight:750;letter-spacing:-.01em;color:#29323B;margin-bottom:12px}
.ca-result-factor-row{padding:10px 0;border-top:1px solid #EEF0F2;display:flex;align-items:flex-start;gap:11px;min-width:0}
.ca-result-factor-number{font-size:.71rem;color:#65717D;border:1px solid #DFE3E6;border-radius:3px;padding:4px 6px;min-width:27px;text-align:center;margin-top:1px}
.ca-result-factor-title{font-size:.85rem;color:#28313B;font-weight:700;line-height:1.4}
.ca-result-factor-answer{font-size:.78rem;color:#68727C;line-height:1.45;margin-top:3px;overflow-wrap:anywhere}
.ca-result-empty{font-size:.83rem;color:#6F7982;line-height:1.5}
.ca-result-helpnote{font-size:.79rem;color:#65707C;margin:5px 0 17px;line-height:1.65}
@media(max-width:720px){.ca-result-grid{grid-template-columns:1fr;gap:10px}.ca-result-main{padding:18px}.ca-result-figure{font-size:3.5rem}.ca-result-factor-panel{padding:13px 15px}}
@media(min-width:761px) and (max-width:1450px){
  .ca-result-grid{grid-template-columns:1fr;gap:9px}
  .ca-result-factor-row{padding:6px 0}
  .ca-result-factor-panel{padding:12px 15px}
}
/* Tappable answer buttons: clear text, comfortable whitespace, predictable states. */
[data-testid="stButton"] button{white-space:normal!important;text-align:left!important;min-height:48px;line-height:1.38!important;padding:11px 15px!important}
[data-testid="stButton"] button[kind="primary"]{box-shadow:none!important}
/* Streamlit renders button labels inside p/span/div elements: inherited white is insufficient. */
[data-testid="stButton"] button[kind="primary"],
[data-testid="stButton"] button[kind="primary"] :is(p,span,div),
[data-testid="stButton"] button[data-testid="baseButton-primary"],
[data-testid="stButton"] button[data-testid="baseButton-primary"] :is(p,span,div){
  color:#FFFFFF!important;-webkit-text-fill-color:#FFFFFF!important;
}
[data-testid="stButton"] button[kind="primary"]:is(:hover,:active,:focus-visible) :is(p,span,div),
[data-testid="stButton"] button[data-testid="baseButton-primary"]:is(:hover,:active,:focus-visible) :is(p,span,div){
  color:#FFFFFF!important;-webkit-text-fill-color:#FFFFFF!important;
}
/* Keep secondary options dark on white, including the text Streamlit wraps in <p>. */
[data-testid="stButton"] button[kind="secondary"] :is(p,span,div),
[data-testid="stButton"] button[data-testid="baseButton-secondary"] :is(p,span,div){
  color:#262A30!important;-webkit-text-fill-color:#262A30!important;
}
.ca-v5-action-row{margin:8px 0 16px}
.ca-v5-status{font-size:.81rem;color:#6B727B;margin:9px 0 14px}
.ca-v5-muted{font-size:.78rem;color:#6B727B;line-height:1.55}
[data-testid="stProgress"]{margin-bottom:5px}
[data-testid="stProgress"] [data-testid="stProgressBar"]>div{background:#1C3554!important}
@media(max-width:760px){.ca-brand img{width:185px!important}.ca-v5-hero{font-size:2.1rem}.ca-v5-question{font-size:1.16rem}}
</style>''', unsafe_allow_html=True)

SECTIONS = {
    'q1':'Background', 'q2':'Background', 'q3':'Background',
    'q14':'School experiences', 'q17':'School experiences',
    'q23':'School experiences', 'q24':'School experiences', 'q87':'School experiences',
    'q26':'Wellbeing', 'q27':'Wellbeing', 'q84':'Wellbeing',
    'q80':'Digital life',
    'q76':'Daily habits', 'q85':'Daily habits',
    'q36':'Other behaviours', 'q42':'Other behaviours', 'q48':'Other behaviours',
    'q99':'Home environment', 'q89':'Home environment',
}
PAGES = ['Overview', 'Try the AI', 'Research Findings', 'Support & About']

@st.cache_resource(show_spinner='Loading the research model…')
def model_cached():
    return get_model()

@st.cache_data(show_spinner=False)
def global_ranking():
    return pd.read_csv(ROOT/'data'/'01_SHAP_19Predictor_Ranking.csv', encoding='utf-8-sig')


def esc(t):
    return html.escape(str(t), quote=True)


def change_page(page: str):
    st.session_state['site_page'] = page


def jump_question(i: int):
    st.session_state['site_page'] = 'Try the AI'
    st.session_state['active_q'] = min(18, max(0, int(i)))
    st.session_state['show_result'] = False


def pick_preset(name: str):
    st.session_state['preset_name'] = name
    st.session_state['answers'] = PRESETS[name].copy() if name in PRESETS else {q: None for q in PREDICTORS}
    st.session_state['active_q'] = 0
    st.session_state['show_result'] = False
    st.session_state['reviewed'] = []


def choose(q: str, code: str | None):
    st.session_state['answers'][q] = code
    reviewed = st.session_state.get('reviewed', [])
    if q not in reviewed:
        reviewed.append(q)
    st.session_state['reviewed'] = reviewed
    st.session_state['show_result'] = False
    idx = PREDICTORS.index(q)
    if idx < len(PREDICTORS)-1:
        st.session_state['active_q'] = idx + 1


def show_prediction():
    st.session_state['show_result'] = True


def edit_answers():
    st.session_state['show_result'] = False


def init_state():
    st.session_state.setdefault('site_page', 'Overview')
    st.session_state.setdefault('preset_name', 'A · Everyday example')
    st.session_state.setdefault('answers', PRESETS['A · Everyday example'].copy())
    st.session_state.setdefault('active_q', 0)
    st.session_state.setdefault('reviewed', [])
    st.session_state.setdefault('show_result', False)


def make_score_card(label, value, explanation):
    st.markdown(
        f'<div class="ca-v5-panel"><div class="ca-v5-eyebrow">{esc(label)}</div>'
        f'<div class="ca-v5-number">{esc(value)}</div>'
        f'<div class="ca-v5-caption">{esc(explanation)}</div></div>',
        unsafe_allow_html=True,
    )


def compact_disclaimer():
    st.markdown('''<div class="ca-v5-disclaimer">
    <b>AI Prediction Disclaimer</b><br>
    This is an AI-generated estimate from a CatBoost model trained on the <b>CDC YRBS 2023</b> US student survey.
    It estimates how a respondent with these answers might have <b>reported electronic bullying in the past 12 months</b>.
    It does <b>not</b> predict future bullying.<br><br>
    <b>F1-score: 0.6091</b> — measures how well the model balances finding actual reported Yes cases
    (recall) with avoiding incorrect Yes predictions (precision).<br>
    <b>Accuracy: 85.19%</b> — overall proportion of correct Yes/No predictions in repeated internal
    cross-validation. The majority of respondents answered No, so accuracy alone can be misleading.<br><br>
    <b>Not an official assessment or confirmation.</b> This model is intended only for education and research.
    Individual results can be incorrect; it has not been validated with Malaysian students.
    If concerned about cyberbullying, speak to a counsellor, a trusted person or a relevant support service.
    Do not base personal or school decisions on this AI result.
    </div>''', unsafe_allow_html=True)


def global_search():
    with st.popover('Find a keyword', use_container_width=True):
        query = st.text_input('Find in CyberAware', placeholder='Try Q24, SHAP, F1, accuracy, counsellor…', key='global_find')
        if query.strip():
            term = query.strip().lower()
            topic_hits = [
                ('F1-score / Accuracy / ROC-AUC', 'Research Findings', None, 'f1 accuracy auc roc performance precision recall metrics'),
                ('SHAP feature importance', 'Research Findings', None, 'shap explainability importance school bullying'),
                ('Prediction disclaimer', 'Try the AI', None, 'disclaimer warning model prediction probability'),
                ('Support and contact advice', 'Support & About', None, 'support counsellor trusted help talian kasih befrienders cyber999 mcmc emergency 15999 helpline author kong ern qzhi'),
            ]
            hits = [(label,page,idx) for label,page,idx,aliases in topic_hits if term in (label+' '+aliases).lower()]
            for idx,q in enumerate(PREDICTORS):
                spec = QUESTION_LABELS[q]
                if term in (q+' '+spec['name']+' '+spec['question']).lower():
                    hits.append((f'{q.upper()} · {spec["name"]}', 'Try the AI',idx))
            if not hits:
                st.caption('No matching topics. Try a question ID, predictor name, or metric.')
            for k,(label,page,idx) in enumerate(hits[:8]):
                if idx is None:
                    st.button(label, key=f'find_topic_{k}', use_container_width=True, on_click=change_page, args=(page,))
                else:
                    st.button(label, key=f'find_question_{k}', use_container_width=True, on_click=jump_question, args=(idx,))
        else:
            st.caption('Find a question or a research term without scrolling through the website.')


def render_overview():
    """Desktop: branded image on the left, research summary/actions on the right.

    Streamlit automatically stacks both columns on narrow viewports.
    """
    mark_bytes=(ROOT / 'assets' / 'cyberaware_mark_large.png').read_bytes()
    mark_uri='data:image/png;base64,' + base64.b64encode(mark_bytes).decode('ascii')
    logo_col, content_col = st.columns([0.98, 1.02], gap='large')
    with logo_col:
        st.markdown(f'''<section class="ca-home-left" aria-label="CyberAware brand">
          <div class="ca-home-brand-combo">
            <img class="ca-home-mark" src="{mark_uri}" alt="CyberAware mark">
            <div class="ca-home-wordmark">
              <div class="ca-home-name">Cyber<span class="aware">Aware</span></div>
              <div class="ca-home-tagline">Recognise · Respond · Stay Safe</div>
            </div>
          </div>
          <div class="ca-home-logo-under">INSIGHT LAB &nbsp; / &nbsp; RESEARCH DEMONSTRATION</div>
        </section>''', unsafe_allow_html=True)
    with content_col:
        st.markdown('''<section class="ca-home-right" aria-label="About the CyberAware research">
          <div class="ca-home-eyebrow">Sunway University &nbsp; / &nbsp; Capstone Project 2</div>
          <h1 class="ca-home-title">Understanding electronic bullying through explainable AI.</h1>
          <p class="ca-home-description">Explore how school experiences, wellbeing and everyday behaviours
          relate to students' self-reported electronic bullying experiences. Try a fictional student profile,
          see the model's estimate, and discover what shaped its prediction.</p>
          <div class="ca-home-method">CDC YRBS 2023 &nbsp; · &nbsp; 19 predictors &nbsp; · &nbsp; CatBoost + SHAP</div>
        </section>''', unsafe_allow_html=True)
        btn1, btn2 = st.columns(2, gap='small')
        with btn1:
            st.button('Try the AI demo', type='primary', use_container_width=True,
                      on_click=change_page, args=('Try the AI',), key='home_start')
        with btn2:
            st.button('Explore the research', use_container_width=True,
                      on_click=change_page, args=('Research Findings',), key='home_findings')
        st.markdown('<div class="ca-home-after">Fictional examples only · No account needed</div>', unsafe_allow_html=True)
    st.markdown('''<div class="ca-home-divider"></div>
      <div class="ca-home-steps" aria-label="How CyberAware works">
        <div class="ca-home-step"><div class="ca-home-step-index">01 / EXPLORE</div>
        <div class="ca-home-step-title">Choose a fictional profile</div>
        <div class="ca-home-step-copy">Answer questions with simple MCQ-style selections.</div></div>
        <div class="ca-home-step"><div class="ca-home-step-index">02 / PREDICT</div>
        <div class="ca-home-step-title">See the AI estimate</div>
        <div class="ca-home-step-copy">Understand the probability of a Yes survey response.</div></div>
        <div class="ca-home-step"><div class="ca-home-step-index">03 / EXPLAIN</div>
        <div class="ca-home-step-title">See what influenced it</div>
        <div class="ca-home-step-copy">Explore model explanations and trusted support.</div></div>
      </div><div class="ca-home-purpose">Research demonstration of past self-reported experiences, not future risk or an official assessment.</div>''',
        unsafe_allow_html=True)


def render_question_search():
    with st.popover('Find / jump to a question', use_container_width=True):
        term = st.text_input('Search questions', placeholder='school bullying, Q24, social media…', key='question_find').strip().lower()
        if term:
            matches = [(i,q) for i,q in enumerate(PREDICTORS) if term in (q + ' ' + QUESTION_LABELS[q]['name'] + ' ' + QUESTION_LABELS[q]['question']).lower()]
        else:
            matches = [(i,q) for i,q in enumerate(PREDICTORS)]
        for i,q in matches:
            name = QUESTION_LABELS[q]['name']
            st.button(f'{i+1:02d} · {q.upper()} — {name}', on_click=jump_question, args=(i,), key=f'qjump_{q}', use_container_width=True)
        if not matches:
            st.caption('No matching question.')


def render_survey():
    st.markdown('<div class="ca-v5-kicker">INTERACTIVE LAB</div>', unsafe_allow_html=True)
    st.markdown('<div class="ca-v5-hero" style="font-size:2.18rem">Explore the AI.</div>', unsafe_allow_html=True)
    st.markdown('<p class="ca-intro">Choose a fictional profile or start blank. Select answers to explore how the prediction changes.</p>', unsafe_allow_html=True)
    if st.session_state['show_result']:
        render_prediction()
        return

    st.markdown('<div class="ca-v5-eyebrow">Choose a starting point</div>',unsafe_allow_html=True)
    cols = st.columns(4, gap='small')
    presets = list(PRESETS)+['Blank profile']
    labels = ['A · Everyday', 'B · More concerns', 'C · Some missing', 'Start blank']
    for col, p, label in zip(cols,presets,labels):
        with col:
            selected = st.session_state['preset_name'] == p
            st.button(label, type='primary' if selected else 'secondary', use_container_width=True,
                      key=f'preset_{p}',on_click=pick_preset,args=(p,))
    st.caption('Examples are fictional. Preset answers can be edited.')
    st.markdown('<div class="ca-v5-rule"></div>', unsafe_allow_html=True)

    idx = st.session_state['active_q']
    q = PREDICTORS[idx]
    question = QUESTION_LABELS[q]
    answered = sum(st.session_state['answers'].get(x) is not None for x in PREDICTORS)
    c1,c2=st.columns([3.15,1],gap='large')
    with c1:
        st.markdown(f'<div class="ca-v5-eyebrow">{esc(SECTIONS[q])} &nbsp; / &nbsp; Question {idx+1:02d} of 19 &nbsp; / &nbsp; {esc(q.upper())}</div>', unsafe_allow_html=True)
        st.progress((idx+1)/len(PREDICTORS))
        st.markdown(f'<div class="ca-v5-question">{esc(question["question"])}</div>',unsafe_allow_html=True)
        st.markdown('<div class="ca-v5-muted">Select an answer to continue.</div>',unsafe_allow_html=True)
        codes = list(question['codes'].items())
        choices = [(code, title) for code,title in codes] + [('MISSING', 'Skip this question')]
        optcols = st.columns(2, gap='small')
        for k,(code,text_label) in enumerate(choices):
            selected = (st.session_state['answers'].get(q) is None and q in st.session_state.get('reviewed', [])) if code == 'MISSING' else st.session_state['answers'].get(q) == code
            with optcols[k%2]:
                st.button(f'{chr(65+k) if k<26 else "·"}  {text_label}',
                          key=f'opt_{q}_{code}',
                          type='primary' if selected else 'secondary',
                          on_click=choose,args=(q,None if code=='MISSING' else code),
                          use_container_width=True)
    with c2:
        st.markdown(f'<div class="ca-v5-status"><b>{answered}/19</b> answers recorded</div>', unsafe_allow_html=True)
        render_question_search()
        st.button('See AI prediction',type='primary',use_container_width=True,on_click=show_prediction,
                  disabled=answered==0,key='go_prediction')
        if st.session_state['preset_name'] != 'Blank profile':
            st.caption('Remaining answers use the selected fictional profile.')

    st.markdown('<div class="ca-v5-rule"></div>', unsafe_allow_html=True)
    back,nextcol=st.columns(2,gap='small')
    with back:
        st.button('Previous question',disabled=idx==0,use_container_width=True,key='back_q',
                  on_click=jump_question,args=(idx-1,))
    with nextcol:
        st.button('Next question' if idx<18 else 'View final prediction',
                  use_container_width=True,type='secondary' if idx<18 else 'primary', key='next_q',
                  on_click=jump_question if idx<18 else show_prediction,
                  args=(idx+1,) if idx<18 else (), disabled=(idx==18 and answered==0))
    st.caption('For research demonstration only. Please use fictional answers, not real students’ personal information.')


def local_shap_chart(contrib: pd.DataFrame):
    top = contrib.head(8).iloc[::-1]
    labels = [f'{v.upper()} · {n}' for v,n in zip(top['Variable'],top['Predictor'])]
    values = top['SHAP (log-odds)'].tolist()
    figure = go.Figure(go.Bar(
        x=values, y=labels, orientation='h',
        marker_color=['#1D3554' if v>=0 else '#9DA5AE' for v in values],
        customdata=top['Recorded answer'].to_list(),
        hovertemplate='%{y}<br>Answer: %{customdata}<br>SHAP = %{x:+.3f} log-odds<extra></extra>',
    ))
    figure.add_vline(x=0,line_color='#CDD2D7',line_width=1)
    figure.update_layout(height=370,margin=dict(l=5,r=12,t=8,b=48),font=dict(size=12,color='#40464D'),
        xaxis=dict(title='SHAP contribution to model score (log-odds)',gridcolor='#ECEEF0',zeroline=False),
        yaxis=dict(title='',automargin=True,showgrid=False),paper_bgcolor='#FFFFFF',plot_bgcolor='#FFFFFF',showlegend=False)
    return figure


def plain_language_factors(contrib: pd.DataFrame, top_n: int = 5) -> str:
    """Summarise the top *actual* local CatBoost SHAP contributors, grouped by sign.

    SHAP represents movement from the fitted model's baseline on the log-odds scale.
    It is not a causal explanation or a direct probability percentage-point change.
    """
    positive_rows = contrib[contrib['SHAP (log-odds)'] > 0]
    negative_rows = contrib[contrib['SHAP (log-odds)'] < 0]
    # Show meaningful examples in BOTH directions where available; just taking the
    # global top five can hide a whole direction even when it exists.
    strongest_positive = positive_rows['Absolute impact'].sum()
    strongest_negative = negative_rows['Absolute impact'].sum()
    if strongest_positive >= strongest_negative:
        positive_count, negative_count = 3, 2
    else:
        positive_count, negative_count = 2, 3
    positive_count = min(positive_count, len(positive_rows), top_n)
    negative_count = min(negative_count, len(negative_rows), top_n - positive_count)
    if positive_count + negative_count < top_n:
        remaining = top_n - positive_count - negative_count
        add_positive = min(remaining, len(positive_rows)-positive_count)
        positive_count += add_positive
        remaining -= add_positive
        negative_count += min(remaining, len(negative_rows)-negative_count)
    parts = []
    for positive, title in (
        (True, 'Pushed the model estimate higher'),
        (False, 'Pushed the model estimate lower'),
    ):
        items = positive_rows.head(positive_count) if positive else negative_rows.head(negative_count)
        rows = []
        for i, (_, rec) in enumerate(items.iterrows(), start=1):
            question = esc(str(rec['Variable']).upper())
            label = esc(rec['Predictor'])
            answer = esc(rec['Recorded answer'])
            rows.append(
                '<div class="ca-result-factor-row">'
                f'<span class="ca-result-factor-number">{i:02d}</span>'
                '<div>'
                f'<div class="ca-result-factor-title">{question} · {label}</div>'
                f'<div class="ca-result-factor-answer">Selected answer: {answer}</div>'
                '</div></div>'
            )
        if not rows:
            rows = ['<div class="ca-result-empty">None among the five largest contributions for this example.</div>']
        parts.append('<div class="ca-result-factor-panel">'
            f'<div class="ca-result-factor-h">{esc(title)}</div>' + ''.join(rows) + '</div>')
    return '<div class="ca-result-grid">' + ''.join(parts) + '</div>'


def result_summary_html(probability: float) -> str:
    """Use cautious, user-facing language: probability of survey Yes, not future risk."""
    pct = f'{probability:.1%}'
    return (
        '<div class="ca-result-main">'
        '<div class="ca-result-kicker">AI-generated estimate · Survey response</div>'
        f'<div class="ca-result-figure">{pct}</div>'
        '<div class="ca-result-caption">Estimated probability of a <b>Yes</b> response to the '
        'YRBS electronic-bullying question</div>'
        '<div class="ca-result-meaning"><b>What does this mean?</b> '
        'Based on the answers in this fictional profile, the AI model estimates a '
        f'<b>{pct} probability</b> that a respondent with this response pattern would '
        'report having experienced electronic bullying <b>during the past 12 months</b>.</div>'
        '<div class="ca-result-note">This is a statistical estimate—not a statement '
        'about what actually happened to a person, and not a prediction of future bullying.</div>'
        '</div>'
    )


def render_prediction():
    st.markdown('<div class="ca-v5-kicker">AI PREDICTION / EXPLAINED</div>', unsafe_allow_html=True)
    st.markdown('<div class="ca-v5-hero" style="font-size:2.18rem">Your result, explained.</div>',unsafe_allow_html=True)
    with st.spinner('Calculating CatBoost prediction and SHAP explanation…'):
        try:
            res = predict_and_explain(model_cached(), st.session_state['answers'])
        except Exception as err:
            st.error('The research model could not calculate this prediction. Please check the model files.')
            with st.expander('Technical diagnostic'):
                st.code(f'{type(err).__name__}: {err}')
            st.button('Back to the questions',on_click=edit_answers)
            return

    # Two balanced desktop panels use the restored full page width.
    # Streamlit stacks these columns on narrow/mobile viewports.
    result_col, factors_col = st.columns([0.92, 1.08], gap='large')
    with result_col:
        st.markdown(result_summary_html(res['probability']), unsafe_allow_html=True)
        if res['unanswered_count']:
            st.warning(f'{res["unanswered_count"]} question(s) were left unanswered. '
                       'The AI used its trained missing-response category; treat this estimate with extra caution.')
    with factors_col:
        st.markdown('<div class="ca-result-section">What shaped this estimate?</div>',unsafe_allow_html=True)
        st.markdown('<div class="ca-v5-slim">Key factors moving the score in each direction, based on the selected answers.</div>', unsafe_allow_html=True)
        st.markdown(plain_language_factors(res['contributions'], top_n=5), unsafe_allow_html=True)
    st.markdown('<div class="ca-result-helpnote">“Higher” and “lower” describe how each answer '
                'moved the model score relative to its baseline. They do not mean the answer caused '
                'cyberbullying or changed someone’s real-world risk by a fixed percentage.</div>', unsafe_allow_html=True)

    a,b=st.columns(2, gap='small')
    with a:
        st.button('Change answers',use_container_width=True,on_click=edit_answers,key='change_answers')
    with b:
        st.button('Find support & guidance',use_container_width=True,on_click=change_page,
                  args=('Support & About',),key='result_support')

    with st.expander('Explore the detailed SHAP chart & technical results'):
        st.caption('Dark bars increase the model score; grey bars decrease it. '
                   'SHAP values are measured in log-odds—not probability percentage points.')
        st.plotly_chart(local_shap_chart(res['contributions']),use_container_width=True,
                        config={'displayModeBar':False},key='v54_local_shap')
        st.markdown(f'**Research classification:** Q25 = {"Yes" if res["predicted_yes"] else "No"} '
                    f'(classification threshold {res["threshold"]:.0%}). '
                    'This category is a model output, not a confirmation of anyone’s experience.')
        st.dataframe(res['contributions'][['Variable','Predictor','Recorded answer',
                        'SHAP (log-odds)']],hide_index=True,use_container_width=True)
        st.caption(f'Baseline log-odds = {res["base_raw"]:+.6f}; '
                   f'model raw score = {res["model_raw"]:+.6f}; '
                   f'SHAP additivity error = {res["additivity_error"]:.2e}.')

    st.markdown('<div class="ca-v5-rule"></div>',unsafe_allow_html=True)
    st.markdown('<div class="ca-result-section">How reliable is this estimate?</div>',unsafe_allow_html=True)
    compact_disclaimer()

def render_findings():
    st.markdown('<div class="ca-v5-kicker">RESEARCH FINDINGS / RO1 + RO2</div>',unsafe_allow_html=True)
    st.markdown('<div class="ca-v5-hero" style="font-size:2.2rem">Research findings.</div>',unsafe_allow_html=True)
    st.markdown('<p class="ca-intro">Explore how the model performed and which survey answers influenced its predictions.</p>',unsafe_allow_html=True)
    cols = st.columns(4,gap='small')
    for col,name,value,note in zip(cols,
        ['F1-score','Accuracy','Average Precision','ROC-AUC'],
        [f'{METRICS["mean_F1"]:.4f}',f'{METRICS["mean_accuracy"]:.2%}',f'{METRICS["mean_AP"]:.4f}',f'{METRICS["mean_ROC_AUC"]:.4f}'],
        ['Precision–recall balance','Overall correct Yes/No','Quality of Yes ranking','Class separation']):
        with col:make_score_card(name,value,note)
    st.markdown('**How to read these numbers**')
    st.markdown('**F1** balances how often predicted Yes cases are correct (Precision) and how many actual Yes cases are found (Recall). **Accuracy** counts all correct Yes/No classifications, but the dataset contains many more No than Yes responses. **AP** assesses positive-class ranking over different thresholds. **ROC-AUC** measures how often a Yes respondent receives a higher score than a No respondent.')
    st.caption('Means from the 7F experiment: two random seeds × three outer folds on the original training portion. This is internal repeated validation, not independent external validation.')
    st.markdown('<div class="ca-v5-rule"></div>',unsafe_allow_html=True)
    st.markdown('### RO2 · What influenced CatBoost most?')
    ranking=global_ranking()
    display=ranking[['Variable','Predictor','Mean_abs_SHAP_log_odds','Percent_of_total_abs_SHAP']].head(5)
    for rec in display.to_dict('records'):
        st.markdown(f'<div class="ca-v5-slim" style="margin:7px 0 5px"><b>{esc(rec["Variable"].upper())} — {esc(rec["Predictor"])}</b><span style="float:right">{rec["Percent_of_total_abs_SHAP"]:.2f}%</span></div>',unsafe_allow_html=True)
        st.progress(min(1.0,float(rec['Percent_of_total_abs_SHAP'])/100.0))
    st.caption('Share of total mean absolute SHAP importance (1,200 training examples), not share of cyberbullying cases or a causal effect.')
    with st.expander('Show all 19 predictors'):
        shown=ranking[['Rank','Variable','Predictor','Mean_abs_SHAP_log_odds','Percent_of_total_abs_SHAP']].copy()
        shown.columns=['Rank','Question','Predictor','Mean |SHAP| (log-odds)','Share (%)']
        st.dataframe(shown,hide_index=True,use_container_width=True)
    with st.expander('Explore official RO2 charts'):
        choice=st.radio('Plot', ['Global importance','Beeswarm','Q24 response comparison'],horizontal=True)
        imgs={'Global importance':'01_SHAP_Global_Importance_Bar.png',
              'Beeswarm':'02_SHAP_Beeswarm.png',
              'Q24 response comparison':'03_Response_SHAP_Q24.png'}
        st.image(ROOT/'assets'/'research'/imgs[choice],use_container_width=True)
        st.caption('SHAP values refer to model contribution on a log-odds scale. Beeswarm colours represent original answer-code values, not automatically greater risk.')
    st.markdown('<div class="ca-v5-rule"></div>',unsafe_allow_html=True)
    st.markdown('### Important limitation: Q24 = No')
    st.write('Among the 1,200 training explanation cases, the model frequently missed respondents who said Q25 = Yes despite answering Q24 = No. This helps explain the moderate positive-class F1, but it is not a new independent performance test.')
    st.caption('The US YRBS is self-reported and cross-sectional. SHAP reveals the fitted model’s predictive associations, not causes. Original holdout data had been examined earlier in RO1 and are not described as untouched.')


def render_support():
    st.markdown('<div class="ca-v5-kicker">HELP / TRANSPARENCY / ABOUT</div>',unsafe_allow_html=True)
    st.markdown('<div class="ca-v5-hero" style="font-size:2.1rem">People matter more than predictions.</div>',unsafe_allow_html=True)
    st.markdown('<p class="ca-intro">CyberAware is a research demonstration, not an official cyberbullying assessment. An AI score cannot confirm or dismiss someone’s experience.</p>',unsafe_allow_html=True)
    st.markdown('### Support & reporting in Malaysia')
    st.markdown('''<div class="ca-v5-support-grid">
      <div class="ca-v5-support-card">
        <div class="ca-v5-support-title">Talian Kasih</div>
        <div class="ca-v5-support-desc">Welfare, protection and support for people who need help.</div>
        <div class="ca-v5-support-contact"><a href="tel:15999">15999</a></div>
        <div class="ca-v5-support-meta">24 hours · WhatsApp: <a href="https://wa.me/60192615999" target="_blank" rel="noopener noreferrer">019-261 5999</a></div>
        <div class="ca-v5-support-link"><a href="https://www.malaysia.gov.my/en/topics/talian-kasih-15999" target="_blank" rel="noopener noreferrer">Official information</a></div>
      </div>
      <div class="ca-v5-support-card">
        <div class="ca-v5-support-title">Befrienders Kuala Lumpur</div>
        <div class="ca-v5-support-desc">Confidential emotional support when feeling distressed or overwhelmed.</div>
        <div class="ca-v5-support-contact"><a href="tel:+60376272929">03-7627 2929</a></div>
        <div class="ca-v5-support-meta">24 hours · Emotional support helpline</div>
        <div class="ca-v5-support-link"><a href="https://befrienders.org.my/get-help/" target="_blank" rel="noopener noreferrer">Official support website</a></div>
      </div>
      <div class="ca-v5-support-card">
        <div class="ca-v5-support-title">MCMC complaint portal</div>
        <div class="ca-v5-support-desc">Submit complaints about harmful or abusive online content.</div>
        <div class="ca-v5-support-contact">Online reporting</div>
        <div class="ca-v5-support-meta">Malaysia Communications and Multimedia Commission</div>
        <div class="ca-v5-support-link"><a href="https://aduan.mcmc.gov.my/" target="_blank" rel="noopener noreferrer">Open official complaint portal</a></div>
      </div>
      <div class="ca-v5-support-card">
        <div class="ca-v5-support-title">Cyber999 · MyCERT</div>
        <div class="ca-v5-support-desc">Report computer-security incidents such as phishing or account compromise.</div>
        <div class="ca-v5-support-contact"><a href="tel:1300882999">1-300-88-2999</a></div>
        <div class="ca-v5-support-meta">Telephone monitored during office hours (8:30 am–5:30 pm)</div>
        <div class="ca-v5-support-link"><a href="https://www.cybersecurity.my/portal-main/services/cyber999-overview" target="_blank" rel="noopener noreferrer">Official Cyber999 information</a></div>
      </div>
    </div>''', unsafe_allow_html=True)
    st.caption('You can also speak to a counsellor, teacher, family member or someone you trust. Keep evidence of online harassment when safe to do so and use the reporting tools on the affected platform. For immediate danger in Malaysia, call 999.')
    st.markdown('<div class="ca-v5-rule"></div>',unsafe_allow_html=True)
    compact_disclaimer()
    st.markdown('**About this research**')
    st.markdown('<div class="ca-v5-author">Author: <b>Kong Ern Qzhi</b></div>', unsafe_allow_html=True)
    st.write('CyberAware Insight Lab is a Sunway University Capstone Project 2 research demonstration. The underlying model was trained on structured answers from the CDC YRBS 2023 US national survey, using 19 selected predictors. The project compares model performance (RO1) and examines model-specific SHAP explanations (RO2).')
    st.caption('The browser app runs CatBoost inference locally on the Streamlit server and does not write survey inputs to disk. For public deployment, avoid collecting real personal or sensitive responses and review hosting privacy settings.')


init_state()
header()
nav,search=st.columns([4.6,1.1],gap='small')
with nav:
    active=st.segmented_control('Navigation',PAGES,key='site_page',label_visibility='collapsed',selection_mode='single')
with search:
    global_search()
st.markdown('<div class="ca-v5-rule" style="margin:10px 0 14px"></div>',unsafe_allow_html=True)
page=active or st.session_state['site_page'] or 'Overview'
if page=='Overview': render_overview()
elif page=='Try the AI': render_survey()
elif page=='Research Findings': render_findings()
else: render_support()
st.markdown('<div class="ca-v5-footer"><b>CyberAware · Insight Lab</b> &nbsp; / &nbsp; RECOGNISE · RESPOND · STAY SAFE<br>Author: Kong Ern Qzhi · US CDC YRBS 2023 · Research and educational demonstration only · Not validated for real-world individual assessments.</div>',unsafe_allow_html=True)
