"""Serializable preprocessing definitions with immutable undo/redo history."""
from dataclasses import dataclass
from typing import Literal
import pandas as pd

@dataclass(frozen=True)
class CleaningStep:
    operation: Literal["drop_duplicates", "drop_missing", "fill_numeric_median", "rename"]
    arguments: dict

def apply_steps(frame: pd.DataFrame, steps: list[CleaningStep]) -> pd.DataFrame:
    result = frame.copy()
    for step in steps:
        if step.operation == "drop_duplicates": result = result.drop_duplicates()
        elif step.operation == "drop_missing": result = result.dropna(subset=step.arguments.get("columns"))
        elif step.operation == "fill_numeric_median":
            for column in step.arguments.get("columns") or result.select_dtypes(include="number").columns:
                result[column] = result[column].fillna(result[column].median())
        elif step.operation == "rename": result = result.rename(columns=step.arguments)
    return result

class PipelineHistory:
    def __init__(self): self._states: list[list[CleaningStep]]=[[]]; self._index=0
    @property
    def steps(self): return self._states[self._index]
    def commit(self, step): self._states=self._states[:self._index+1]+[self.steps+[step]]; self._index+=1
    def undo(self): self._index=max(0,self._index-1); return self.steps
    def redo(self): self._index=min(len(self._states)-1,self._index+1); return self.steps
