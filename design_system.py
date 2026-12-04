"""CyberAware's restrained editorial design for Streamlit.
UI helpers only: the research and model calculations are unchanged.
"""
import base64
import html
from pathlib import Path
import streamlit as st

CSS = r"""
<style>
:root{--ink:#18191B;--muted:#61666F;--hair:#E3E5E8;--line:#D5D8DC;--slate:#F5F6F7;--navy:#1D3554;--off:#FBFBFA}
html,body,[data-testid="stApp"]{font-family:'Segoe UI',-apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif;color:var(--ink)}
[data-testid="stAppViewContainer"]{background:#fff}
[data-testid="stHeader"]{background:#fff;border-bottom:0;box-shadow:none}
[data-testid="stDecoration"]{display:none}
[data-testid="stSidebar"]{display:none}
[data-testid="stMainBlockContainer"]{max-width:1240px;padding-top:1.0rem;padding-left:2.15rem;padding-right:2.15rem;padding-bottom:4rem}
#MainMenu{visibility:hidden}
footer{visibility:hidden}
h1,h2,h3,h4{letter-spacing:-.03em;color:var(--ink)}
h1{font-size:clamp(2.2rem,3.3vw,3.05rem)!important;line-height:1.11!important;font-weight:690!important}
h2{font-size:1.56rem!important;font-weight:690!important;line-height:1.23!important}
h3{font-size:1.1rem!important;font-weight:670!important}
p,li{line-height:1.61;color:#41464D}
[data-testid="stCaptionContainer"],small{color:#747A84}
hr{border-color:var(--hair)!important}
[data-testid="stForm"]{border:1px solid var(--hair);border-radius:3px;background:#fff;padding:1.25rem}
[data-testid="stExpander"]{border:1px solid var(--hair);border-radius:3px;background:#fff;overflow:hidden}
[data-testid="stMetric"]{border:0;border-top:1px solid var(--hair);border-radius:0;padding:.9rem 0;background:#fff}
/* Remove decorative alert icons; preserve warning and error text. */
[data-testid="stAlert"]{border:1px solid #E3E5E8!important;background:#F8F8F8!important;border-radius:0!important;box-shadow:none!important;padding:12px 15px!important}
[data-testid="stAlert"] svg,[data-testid="stAlert"] [data-testid="stAlertIcon"],[data-testid="stAlert"] [data-testid="stAlertDynamicIcon"]{display:none!important}
[data-testid="stAlertContent"]{color:#3E434B!important;font-size:.88rem!important;line-height:1.55!important}
[data-testid="stToast"] svg{display:none!important}
[data-testid="stPlotlyChart"]{border:0;border-top:1px solid var(--hair);border-radius:0;background:#fff;padding:5px}
[data-testid="stDataFrame"]{border-radius:6px;overflow:hidden}
[data-testid="stRadio"] [role="radiogroup"]{gap:.6rem;flex-wrap:wrap}
[data-testid="stSegmentedControl"]{margin-top:0!important;margin-bottom:0!important;overflow-x:auto;max-width:100%;}
[data-testid="stSegmentedControl"] [role="radiogroup"]{gap:5px;background:transparent;border:0!important;padding:0!important;}
[data-testid="stSegmentedControl"] button{border-radius:4px!important;background:transparent!important;box-shadow:none!important;color:#5C626A!important;font-size:.85rem!important;font-weight:590!important;border:0!important;padding:9px 14px!important}
[data-testid="stSegmentedControl"] button[aria-checked="true"],[data-testid="stSegmentedControl"] button[aria-pressed="true"]{background:#EFF1F3!important;color:#151719!important;font-weight:720!important}
button[kind="primary"],button[data-testid="baseButton-primary"]{background:#22262B!important;border:1px solid #22262B!important;color:white!important;border-radius:3px!important;box-shadow:none!important;font-weight:650!important;min-height:2.55rem;}
button[kind="primary"]:hover,button[data-testid="baseButton-primary"]:hover{background:#444B53!important;border-color:#444B53!important}
/* The Streamlit button label is a nested paragraph. Override its gray global p rule. */
button[kind="primary"] :is(p,span,div),button[data-testid="baseButton-primary"] :is(p,span,div){color:#FFFFFF!important;-webkit-text-fill-color:#FFFFFF!important}
button[kind="primary"]:is(:hover,:focus-visible,:active) :is(p,span,div),button[data-testid="baseButton-primary"]:is(:hover,:focus-visible,:active) :is(p,span,div){color:#FFFFFF!important;-webkit-text-fill-color:#FFFFFF!important}
button[kind="secondary"],button[data-testid="baseButton-secondary"]{background:#fff!important;color:#262A30!important;border:1px solid #D5D8DC!important;border-radius:3px!important;box-shadow:none!important;font-weight:620!important;min-height:2.55rem;}
button[kind="secondary"]:hover,button[data-testid="baseButton-secondary"]:hover{background:#F6F7F8!important;border-color:#AAB0B6!important}
button:focus-visible{outline:2px solid var(--navy)!important;outline-offset:2px}
[data-testid="stSelectbox"]{margin-top:0}
/* Brand: use the actual supplied artwork; no recreated shield or font. */
.ca-header{display:flex;justify-content:space-between;align-items:center;gap:20px;padding:9px 0 18px;border-bottom:1px solid var(--hair)}
.ca-brand{display:flex;align-items:center;gap:22px;min-width:0}
.ca-brand img{display:block;width:250px;height:auto;max-width:58vw;object-fit:contain}
.ca-brand-sub{padding-left:18px;border-left:1px solid var(--line);min-height:38px;display:flex;flex-direction:column;justify-content:center}
.ca-brand-sub b{font-size:.88rem;letter-spacing:.10em;color:var(--ink)}
.ca-brand-sub span{font-size:.65rem;letter-spacing:.09em;color:#7E838B;margin-top:4px}
.ca-header-right{font-size:.69rem;color:#727983;letter-spacing:.095em;font-weight:660;white-space:nowrap}
.ca-nav-separator{height:1px;background:var(--hair);margin:7px 0 0}
.ca-kicker{font-size:.69rem;font-weight:720;color:#656B73;letter-spacing:.105em;text-transform:uppercase}
.ca-heading{font-size:1.75rem;font-weight:710;letter-spacing:-.037em;line-height:1.21;margin:.5rem 0 .5rem;color:var(--ink)}
.ca-description{color:#626973;font-size:.96rem;line-height:1.68;max-width:830px;margin:0 0 1.1rem}
.ca-rule{height:1px;background:var(--hair);margin:25px 0 22px}
/* Home hero: an editorial two-column spread rather than a solid grey container. */
.ca-hero-copy{padding-top:28px;padding-bottom:12px}
.ca-hero-copy h1{font-size:clamp(2.7rem,4.35vw,4.75rem)!important;font-weight:710!important;letter-spacing:-.062em!important;line-height:1.07!important;margin:18px 0 22px;max-width:650px}
.ca-hero-copy p{font-size:1.06rem;line-height:1.73;color:#59616A;max-width:590px;margin:0 0 17px}
.ca-eyebrow-line{display:flex;gap:11px;align-items:center;color:var(--navy);font-size:.72rem;font-weight:740;letter-spacing:.12em;text-transform:uppercase}
.ca-eyebrow-line:before{display:none}
.ca-research-sheet{border:1px solid var(--hair);background:#FAFAFA;padding:25px 27px 19px;border-radius:2px;margin-top:21px}
.ca-sheet-top{display:flex;justify-content:space-between;gap:10px;border-bottom:1px solid #E1E3E6;padding-bottom:13px;margin-bottom:17px}
.ca-sheet-top b{font-size:.76rem;letter-spacing:.08em;color:#33383D}
.ca-sheet-top span{font-size:.69rem;color:#727983}
.ca-sheet-title{font-size:1.23rem;line-height:1.3;letter-spacing:-.025em;font-weight:690;margin:0 0 16px}
.ca-measure-row{margin:0 0 18px}
.ca-measure-label{font-size:.8rem;color:#424A53;display:flex;justify-content:space-between;gap:6px;align-items:baseline;margin-bottom:8px}
.ca-measure-label b{color:#191B1E;font-size:1.13rem;letter-spacing:-.03em}
.ca-track{height:8px;background:#E6E8EB;border-radius:3px;overflow:hidden}
.ca-fill{height:100%;background:var(--navy);border-radius:3px}
.ca-fill.grey{background:#A9AFB6}
.ca-sheet-foot{border-top:1px solid #E1E3E6;padding-top:12px;font-size:.74rem;color:#747A84;line-height:1.52}
.ca-stat-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;border-top:1px solid var(--hair);border-bottom:1px solid var(--hair);margin:20px 0 29px;padding:18px 0}
.ca-stat{padding:2px 16px;border-right:1px solid var(--hair)}
.ca-stat:first-child{padding-left:0}.ca-stat:last-child{border-right:0}
.ca-stat-number{font-size:1.81rem;font-weight:700;letter-spacing:-.053em;color:#202226;line-height:1.18}
.ca-stat-desc{font-size:.76rem;color:#7A8089;margin-top:5px}
.ca-feature{padding:19px 5px 15px 0;border-top:1px solid #D8DCE0}
.ca-feature-num{font-size:.72rem;font-weight:750;color:#747A83;letter-spacing:.09em}
.ca-feature h3{font-size:1.06rem!important;font-weight:700!important;margin:15px 0 8px;letter-spacing:-.02em}
.ca-feature p{font-size:.88rem;color:#6B717A;margin:0;max-width:320px}
/* Lab tiles and results */
.ca-lab-title{font-size:2.5rem;letter-spacing:-.055em;line-height:1.12;font-weight:710;margin:10px 0 14px}
.ca-lab-intro{max-width:860px;color:#5D646E;font-size:1rem;line-height:1.7;margin:0}
.ca-stagebar{display:flex;align-items:center;gap:0;border-top:1px solid var(--hair);border-bottom:1px solid var(--hair);margin:24px 0 27px;padding:13px 0}
.ca-stage{flex:1;font-size:.75rem;font-weight:660;color:#747B84;letter-spacing:.03em;border-right:1px solid var(--hair);padding:4px 13px}
.ca-stage:first-child{padding-left:0}.ca-stage:last-child{border:0}
.ca-stage b{color:var(--navy);margin-right:9px;font-weight:750}
.ca-profile{min-height:122px;border:0;border-top:1px solid #D8DBDF;border-radius:0;background:#fff;padding:17px 2px 10px;margin-bottom:5px}
.ca-profile.active{border-color:#22262B;background:#fff;box-shadow:none;border-top:2px solid #22262B;padding-top:16px}
.ca-profile-index{font-size:.7rem;color:#717883;letter-spacing:.07em;font-weight:750;margin-bottom:11px}
.ca-profile h3{font-size:1.00rem!important;margin:0 0 8px!important;font-weight:700!important;letter-spacing:-.02em}
.ca-profile p{font-size:.79rem;color:#676E77;line-height:1.55;margin:0}
.ca-selected{border-top:1px solid var(--hair);border-bottom:1px solid var(--hair);padding:14px 0;margin:18px 0}
.ca-selected b{font-size:.95rem;color:#202329}
.ca-selected p{margin:5px 0 0;font-size:.86rem;color:#6C737C}
.ca-answer-tags{display:flex;gap:7px;flex-wrap:wrap;margin:14px 0 5px}
.ca-tag{border:1px solid #E0E3E7;border-radius:4px;font-size:.73rem;color:#525962;background:#FAFAFA;padding:6px 9px}
.ca-output{border:0;border-top:1px solid var(--hair);border-radius:0;background:#fff;padding:19px 1px 12px;margin:5px 0 10px;min-height:154px}
.ca-output.highlight{border-top:2px solid #22262B;padding-top:18px}
.ca-output-kicker{font-size:.72rem;text-transform:uppercase;letter-spacing:.11em;font-weight:730;color:#6D747D}
.ca-output-main{font-size:2.95rem;font-weight:720;letter-spacing:-.063em;line-height:1.08;color:#1F252B;margin:12px 0 12px}
.ca-output-description{font-size:.81rem;line-height:1.6;color:#6E7580;max-width:420px;margin:13px 0 0}
.ca-output-bar{display:none}
.ca-output-bar > div{height:100%;background:var(--navy)}
.ca-output:not(.highlight) .ca-output-bar>div{background:#9DA6B1}
.ca-caution{border-left:2px solid #8A929C;background:#F8F9FA;padding:12px 15px;font-size:.84rem;color:#4D5660;line-height:1.65;margin:18px 0}
.ca-insight{padding:18px 1px;border:0;border-top:1px solid var(--hair);border-radius:0;min-height:125px}
.ca-insight-label{font-size:.68rem;color:#626B76;font-weight:740;letter-spacing:.1em;text-transform:uppercase;margin-bottom:12px}
.ca-insight-title{font-weight:690;font-size:1.05rem;color:#262C32;margin:0 0 9px}
.ca-insight p{font-size:.86rem;margin:0;line-height:1.6;color:#656D76}
.ca-subsection{font-size:1.34rem;font-weight:700;letter-spacing:-.03em;color:#24272B;margin:16px 0 12px}
.ca-footer{border-top:1px solid var(--hair);margin-top:53px;padding-top:20px;display:flex;justify-content:space-between;gap:16px;font-size:.75rem;color:#7A8089;line-height:1.6}
.ca-footer b{font-weight:720;color:#4C525A}
@media(min-width:1150px){[data-testid="stMainBlockContainer"]{padding-top:.9rem}.ca-hero-copy{padding-top:23px}.ca-profile{min-height:138px}}
@media(max-width:1000px){[data-testid="stMainBlockContainer"]{padding:1rem 1.2rem 3rem}.ca-brand img{width:218px}.ca-hero-copy h1{font-size:3.05rem!important}.ca-stage{font-size:.68rem;padding:4px 8px}}
@media(max-width:760px){[data-testid="stMainBlockContainer"]{padding:1rem .9rem 3rem}.ca-header{padding-top:9px}.ca-header-right{display:none}.ca-brand{gap:10px}.ca-brand img{max-width:59vw;width:213px}.ca-brand-sub{padding-left:10px}.ca-brand-sub span{font-size:.55rem}.ca-brand-sub b{font-size:.72rem}.ca-stat-grid{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:18px}.ca-stat:nth-child(2){border-right:0}.ca-stat:nth-child(3){padding-left:0}.ca-hero-copy h1{font-size:2.7rem!important}.ca-stagebar{flex-wrap:wrap;gap:10px}.ca-stage{flex:1 0 40%;border:0;padding-left:0}.ca-lab-title{font-size:2.06rem}.ca-footer{display:block}}
</style>
"""


def safe(value):
    return html.escape(str(value), quote=True)


def header():
    """Full, comfortably padded brand mark and crisp text at every screen size.

    Use the original shield asset at a natural display size. The old compressed
    271x57 lockup is deliberately not stretched inside the slim header.
    """
    source = Path(__file__).resolve().parent / 'assets' / 'cyberaware_mark.png'
    mark = 'data:image/png;base64,' + base64.b64encode(source.read_bytes()).decode('ascii')
    st.markdown(
        '<div class="ca-header" role="banner">'
        '<div class="ca-brand ca-header-brand">'
        '<div class="ca-header-mark-box">'
        f'<img class="ca-header-mark" alt="CyberAware shield logo" src="{mark}">'
        '</div>'
        '<div class="ca-header-wordmark">'
        '<div class="ca-header-name">Cyber<span class="ca-header-aware">Aware</span></div>'
        '<div class="ca-header-tagline">RECOGNISE · RESPOND · STAY SAFE</div>'
        '</div>'
        '<div class="ca-brand-sub"><b>INSIGHT LAB</b><span>RESEARCH DEMONSTRATION</span></div>'
        '</div>'
        '<div class="ca-header-right">SUNWAY UNIVERSITY &nbsp; / &nbsp; CAPSTONE PROJECT 2</div>'
        '</div>',
        unsafe_allow_html=True,
    )


def section(kicker, title, description=''):
    st.markdown(
        f'<div class="ca-kicker">{safe(kicker)}</div><div class="ca-heading">{safe(title)}</div>'
        + (f'<div class="ca-description">{safe(description)}</div>' if description else ''),
        unsafe_allow_html=True,
    )


def info(text, warning=False):
    st.markdown(f'<div class="ca-caution">{safe(text)}</div>', unsafe_allow_html=True)


def result_card(label, value, description, percentage, highlight=False):
    pct = min(100, max(0, float(percentage)))
    klass = 'ca-output highlight' if highlight else 'ca-output'
    st.markdown(
        f'<div class="{klass}"><div class="ca-output-kicker">{safe(label)}</div>'
        f'<div class="ca-output-main">{safe(value)}</div>'
        f'<div class="ca-output-description">{safe(description)}</div></div>',
        unsafe_allow_html=True,
    )


def feature_tile(number, title, description, kind=None):
    st.markdown(
        f'<div class="ca-feature">'
        + (f'<div class="ca-feature-num">{safe(number)}</div>' if number else '')
        + f'<h3>{safe(title)}</h3><p>{safe(description)}</p></div>',
        unsafe_allow_html=True,
    )
