import pandas as pd
from app.ml.preprocessing import CleaningStep, PipelineHistory, apply_steps
def test_preprocessing_and_history_are_reversible():
    history=PipelineHistory(); step=CleaningStep("fill_numeric_median",{})
    history.commit(step); assert history.undo() == []; assert history.redo() == [step]
    assert apply_steps(pd.DataFrame({"x":[1,None,3]}),history.steps).x.tolist() == [1,2,3]
