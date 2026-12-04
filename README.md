# CyberAware V5.8 — Full Header Logo Fix

This version changes **only the navigation-header logo rendering** relative to V5.7. The original shield mark is rendered inside a padded, overflow-visible frame and the CyberAware name/tagline is displayed as crisp text instead of stretching the small raster lockup. Responsive behavior prevents clipping on laptop and mobile widths.

All other functionality, homepage, MCQ survey, CatBoost, SHAP, help contacts, disclaimer, author credit, and Windows launcher are unchanged.

# CyberAware V5.6 — Horizontal Research Homepage

This version modifies **only Overview** of V5.5. It uses a left-right desktop hero: the **original CyberAware logo at left** and a short research introduction plus two functional Streamlit buttons at right. Three brief steps remain in a single horizontal row below. On narrow screens the content automatically stacks vertically for readability.

**Not changed:** survey, MCQ answer behaviour, 19 predictors, original assets, CatBoost/SHAP engines and trained model, Research Findings, Prediction Result, Disclaimer, support contacts, author credit, CSS for other pages, and Windows launcher/error handling.

Launch: Extract All → open this folder → double-click `START_CYBERAWARE_V5.bat`. Windows launcher searches for an available port. Screenshots are static layout previews, not a live Windows/Streamlit browser recording.

---

# CyberAware Insight Lab V5.5 — Full Desktop + Research Homepage

**Changes in this version**

- Corrected the V5.4 page-width regression. Although Streamlit used `layout="wide"`, an extra CSS rule constrained all pages to **1080 px**. The new responsive layout uses the available desktop width with a generous maximum of 1820 px and retains comfortable margins on laptops and phones.
- Redesigned **Overview** into a real research homepage: original large CyberAware logo centered, Sunway University CP2 context, a plain-language project introduction, obvious **Try the AI demo** / **Explore the research** actions, and a concise three-step introduction.
- Prediction Result uses more desktop horizontal space by placing the probability explanation and SHAP factors side by side. On mobile, these stack. Technical results and disclaimer remain available as before.

**Unchanged:** original logo files, branding/colors, all 19 survey questions, MCQ logic, three fictional profiles, CatBoost model and SHAP engine, research results, helplines, author credit, disclaimer text, and the Windows auto-port launcher/error log.

**Display note:** The homepage is designed to fit the opening experience comfortably on typical desktop screens; full research tables and detailed results will naturally need vertical scrolling. Browser zoom and Windows display scaling also affect how much is visible. Test with a maximised browser at 100% zoom.

# CyberAware V5.4 — Prediction Result Clarity Update

**Based directly on the working V5.3 Final Support & Author build.** Only the prediction-result view and its presentation CSS were modified; all assets, original CyberAware branding and logo, MCQ survey, research findings, support contacts, author credit, CatBoost model, SHAP engine, Windows launcher and dependency files are unchanged.

## Changes limited to the Prediction Result
- Clear estimated probability, explicitly defined as the model's estimate of a **Yes response about electronic bullying during the past 12 months** (not future risk).
- One plain-English explanation, with a clear statement that this does not confirm personal experience.
- Five largest **actual local SHAP contributions**, split into "Pushed higher" and "Pushed lower", showing the exact recorded answer. Does not present log-odds as probability changes or claim causality.
- Full SHAP bar plot, all 19 contributions and technical research threshold inside a collapsed technical expander.
- Existing Prof Chua-required F1/accuracy explanations, safety disclaimer and support guidance remain visible below; additional quick link to Support & About.
- Sensitive unanswered inputs retain the existing warning.

## Start on Windows
1. Right click the ZIP → Extract All.
2. Open `CyberAware_V5_4_Clear_Results` folder.
3. Double-click `START_CYBERAWARE_V5.bat` (the V5.2 launch repair is unchanged).
4. Follow the Local address displayed in CMD; a free port is automatically selected.

## Important
The packaged CatBoost model, threshold 0.29 and performance figures are unchanged. The 0.6091 F1 and 85.19% accuracy are **mean repeated internal cross-validation performance**, not independent external validation or a personal reliability guarantee. The program is a research demonstration based on US YRBS data and must not be used as an official assessment or diagnosis. No new model was trained for this UI-only update.

## Verification
Run `python test_engine.py` for real CatBoost/SHAP checks; `python test_ui_logic_without_streamlit.py` runs a headless import/render smoke test (not a real browser test). Test the actual interface on Windows with Streamlit as well.

---

# CyberAware V5.3 — Support Contacts & Author Credit

Only the **Support & About** content, footer author credit, and related keyword-search text were updated. All V5.2 launch fixes, original branding, MCQ navigation, CatBoost model, SHAP explanations, and performance disclaimer are preserved.

**Verified Malaysia support contacts (checked 4 December 2026):** Talian Kasih 15999 / WhatsApp 019-261 5999; Befrienders KL 03-7627 2929; MCMC official complaints portal https://aduan.mcmc.gov.my/; Cyber999 1-300-88-2999 (office hours). Each service has a distinct purpose. The app gives direct links to authoritative information.

**Author:** Kong Ern Qzhi (Support & About page and site footer).

---

# CyberAware V5.2 - Windows Launcher Repair

**Fix for: the CMD window flashes and disappears / previously port 8515 was occupied.**

1. Right-click the ZIP and select **Extract All**. Do not run BAT files while still inside the ZIP.
2. Open the extracted **CyberAware_V5_2_Launch_Repair** folder.
3. Double-click **START_CYBERAWARE_V5.bat**. A Command Prompt opens and **stays open even if an error occurs**.
4. If it starts successfully, open the **Local address** shown in CMD, such as `http://127.0.0.1:8515` or `:8516`.
5. If it fails, open **cyberaware_launch_log.txt** in the same folder and send ChatGPT the last 15-20 lines. You can also copy the text displayed in CMD.

**What changed:** Only the Windows launch/diagnostic scripts were updated. `app.py`, CatBoost model, Logo, MCQ interface, SHAP analysis, research data, colors and disclaimer are identical to the previous V5.1 Auto Port Fix ZIP. Port scanning 8515-8565 is preserved.

**Alternative manual command** (open Command Prompt inside the extracted folder):

```
py -3 -u bootstrap_cyberaware.py
```

---

# CyberAware V5.1 — Clean MCQ Interface (Test Build)

An actual Streamlit update of the original CyberAware V4.2, retaining the supplied CyberAware logo / grayscale editorial styling.

## What's improved in V5.1

- Primary buttons now use explicit white text throughout Streamlit's nested button-label elements, including hover/selected states.
- Reduced homepage duplication and survey-page microcopy, preserving key navigation, fictional-profile disclosure, AI model details and full safety disclaimer.
- MCQ unanswered choices are no longer visibly selected on untouched blank-profile questions.
- Logo, visual palette, model files and SHAP calculations have not been replaced.

## What's already included

- The 19-question survey uses one question at a time, with clear MCQ-style answer buttons.
- Buttons automatically move to the next question. Use Previous, the jump-to-question search, or keyword search to return to any question.
- Three fictional preset profiles and one blank mode. Presets contain all 19 recorded answer codes.
- Streamlined top navigation: Overview, Try the AI, Research Findings, Support & About, plus a keyword finder.
- Genuine CatBoost RO1-selected model (`.cbm`), original 19-question code sequence and CatBoost native SHAP contributions.
- F1 (0.6091), Accuracy (85.19%), explanations and mandatory AI disclaimer appear beside model predictions.
- Research Findings displays the new CatBoost SHAP importance results, not old Gradient Boosting charts.
- The original logo artwork is reused unchanged.

## Run on Windows

1. Extract the entire ZIP folder.
2. Double-click `START_CYBERAWARE_V5.bat` to launch. Required packages install only if missing. The launcher checks port 8515 first and automatically uses the next available port if it is occupied.
3. The app will normally open in your browser. If not, copy the **Local address** displayed in the black command window (usually `http://127.0.0.1:8515`, but it can be `8516`, `8517`, etc.).
4. Keep the command window open while browsing. Press Ctrl+C to stop.

Manual run with Python 3.11 or 3.12:

```
python -m pip install -r requirements.txt
python launch_cyberaware.py
```

## Model sources / interpretation limits

The shipped model is `CP2_RO2_CatBoost_SHAP_Results/CatBoost_RO1_Selected_19Predictors.cbm` from the user's RO2 experiment. Metadata and global SHAP rankings are copied from the same verified result package. Reference performance metrics are mean six-fold internal cross-validation results from RO1 Notebook 7F, not external verification of the single fitted `.cbm` model. Classification threshold = 0.29 (RO1 7C). SHAP contributions are raw **log-odds**, not direct percentage-point probability changes.

The app is research-only. It estimates the likelihood of a `Q25=Yes` response to a survey question asking about electronic bullying **during the previous 12 months**. It does **not** predict future victimisation, identify causes, provide diagnosis or confirm bullying. The source data are self-reported US survey answers; individual percentages must not be used as definitive risk scores in Malaysia. Avoid entering personally identifying information; sample profiles are fictional. No answers are persisted in files or a database.

## Port already in use?

The previous launcher always used port 8515 and could stop with `Port 8515 is not available` if an earlier Streamlit instance was still running. This updated launcher automatically checks ports 8515–8565 and starts on a free one. It does not stop or interfere with existing processes.

The `[notice] A new release of pip is available` message is an unrelated informational notice, not a CyberAware error.

## Verification

`python test_engine.py` checks: original 19-question coding, exact genuine model inference, two different synthetic profiles, all missing-answer handling, probability bounded in 0–1, native SHAP additivity, and identity of the packaged model/metadata.

**Testing distinction:** `test_engine.py` can be executed on the model engine without Streamlit. The browser interface additionally needs Streamlit installed and must be checked on the target Windows machine.


V5.7 update: homepage hero logo rebuilt with a crisp brand mark plus HTML wordmark for clearer desktop presentation.
