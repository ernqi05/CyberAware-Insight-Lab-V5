"""Local no-Streamlit tests. These run genuine CatBoost predictions."""
import numpy as np
from ca_engine import PREDICTORS, PRESETS, METADATA, get_model, validate_answers, predict_and_explain

model=get_model()
assert len(PREDICTORS)==19
assert len(METADATA['question_labels'])==19
for name,answers in PRESETS.items():
    row=validate_answers(answers)
    assert len(row.columns)==19
    assert list(row.columns)==PREDICTORS
    prediction=predict_and_explain(model,answers)
    assert 0<=prediction['probability']<=1
    assert prediction['contributions'].shape[0]==19
    assert prediction['additivity_error']<1e-7
    assert prediction['unanswered_count']==sum(v is None for v in answers.values())
    print(f'{name}: P(Yes)={prediction["probability"]:.6f}; SHAP error={prediction["additivity_error"]:.2e}')

low=predict_and_explain(model,PRESETS['A · Everyday example'])['probability']
higher=predict_and_explain(model,PRESETS['B · More concerns reported'])['probability']
assert np.isclose(low,0.01903579953536695,atol=1e-10)
assert np.isclose(higher,0.7863661511369279,atol=1e-10)
assert low<higher
blank=predict_and_explain(model,{q:None for q in PREDICTORS})
assert blank['unanswered_count']==19
print(f'All unanswered: P(Yes)={blank["probability"]:.6f}; SHAP error={blank["additivity_error"]:.2e}')
print('PASS: Real CatBoost inference / SHAP / source-code consistency.')
