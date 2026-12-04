"""Exact CatBoost inference and native CatBoost SHAP for CyberAware V5.
No user input is transmitted or saved; the caller stores it only in Streamlit session state.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd
from catboost import CatBoostClassifier, Pool

ROOT = Path(__file__).resolve().parent
METADATA = json.loads((ROOT / 'data' / '08_Model_and_Method_Metadata.json').read_text(encoding='utf-8'))
PREDICTORS = METADATA['predictors_in_order']
QUESTION_LABELS = METADATA['question_labels']
THRESHOLD = float(METADATA['classification_threshold_from_RO1_7C_FULL'])
METRICS = METADATA['reference_cross_validation_results_FROM_SEPARATE_RO1_7F']

# Exact three fictional V4.2 example responses; the full 19-variable input is always present.
PRESETS = {
    'A · Everyday example': {
        'q1':'5','q2':'2','q3':'2','q14':'1','q17':'1','q23':'1','q24':'2',
        'q87':'2','q26':'2','q27':'2','q84':'1','q80':'5','q76':'5',
        'q85':'5','q36':'1','q42':'1','q48':'1','q99':'5','q89':'1',
    },
    'B · More concerns reported': {
        'q1':'5','q2':'1','q3':'2','q14':'3','q17':'2','q23':'3','q24':'1',
        'q87':'3','q26':'1','q27':'2','q84':'4','q80':'6','q76':'3',
        'q85':'3','q36':'1','q42':'1','q48':'1','q99':'3','q89':'3',
    },
    'C · Some unanswered': {
        'q1':'6','q2':'1','q3':'3','q14':'1','q17':'1','q23':None,'q24':None,
        'q87':'2','q26':'1','q27':'2','q84':None,'q80':None,'q76':'5',
        'q85':'4','q36':'1','q42':'1','q48':'1','q99':None,'q89':None,
    },
}


def get_model() -> CatBoostClassifier:
    model_path = ROOT / 'models' / 'CatBoost_RO1_Selected_19Predictors.cbm'
    if not model_path.is_file():
        raise FileNotFoundError(f'Required trained CatBoost model is missing: {model_path}')
    model = CatBoostClassifier()
    model.load_model(str(model_path))
    names = model.feature_names_
    if names and names != PREDICTORS:
        raise ValueError('CatBoost model feature order differs from the RO2 metadata.')
    return model


def validate_answers(answers: dict) -> pd.DataFrame:
    row = {}
    for q in PREDICTORS:
        v = answers.get(q)
        if v is None or str(v).upper() in ('MISSING', '', 'NONE'):
            row[q] = 'MISSING'
        else:
            text = str(v).strip()
            if text not in QUESTION_LABELS[q]['codes']:
                raise ValueError(f'{q}: unsupported original YRBS answer code {text!r}')
            row[q] = text
    return pd.DataFrame([row], columns=PREDICTORS).astype(str)


def predict_and_explain(model: CatBoostClassifier, answers: dict) -> dict:
    row = validate_answers(answers)
    pool = Pool(row, cat_features=PREDICTORS)
    probability = float(model.predict_proba(pool)[0, 1])
    shap_values = np.asarray(model.get_feature_importance(pool, type='ShapValues'), dtype=float)
    shap_contributions = shap_values[0, :-1]
    base = float(shap_values[0, -1])
    raw_model = float(np.asarray(model.predict(pool, prediction_type='RawFormulaVal')).ravel()[0])
    reconstructed = float(base + shap_contributions.sum())
    reconstructed_probability = float(1 / (1 + np.exp(-reconstructed)))
    if not np.isclose(raw_model, reconstructed, rtol=0, atol=1e-6):
        raise AssertionError('SHAP additivity check failed: raw margin is inconsistent.')
    if not np.isclose(probability, reconstructed_probability, rtol=0, atol=1e-8):
        raise AssertionError('SHAP reconstruction check failed: probability is inconsistent.')
    contributions = pd.DataFrame({
        'Variable': PREDICTORS,
        'Predictor': [QUESTION_LABELS[q]['name'] for q in PREDICTORS],
        'Recorded answer': [
            QUESTION_LABELS[q]['codes'].get(row.at[0, q], 'Unanswered') for q in PREDICTORS
        ],
        'SHAP (log-odds)': shap_contributions,
    })
    contributions['Absolute impact'] = contributions['SHAP (log-odds)'].abs()
    contributions = contributions.sort_values('Absolute impact', ascending=False).reset_index(drop=True)
    return {
        'probability': probability,
        'predicted_yes': probability >= THRESHOLD,
        'threshold': THRESHOLD,
        'contributions': contributions,
        'base_raw': base,
        'model_raw': raw_model,
        'additivity_error': abs(raw_model - reconstructed),
        'unanswered_count': int(sum(row.loc[0, q] == 'MISSING' for q in PREDICTORS)),
    }
