from pathlib import Path
from app.domain.models import Experiment
def markdown_report(experiment: Experiment) -> str:
    metrics="\n".join(f"- **{k}**: {v}" for k,v in experiment.metrics.items()) or "- No metrics yet"
    return f"# {experiment.name}\n\n## Configuration\n- Algorithm: {experiment.algorithm}\n- Target: {experiment.target}\n\n## Metrics\n{metrics}\n"
def save_report(experiment: Experiment, folder: Path) -> Path:
    folder.mkdir(parents=True,exist_ok=True); path=folder/f"experiment_{experiment.id}_report.md"; path.write_text(markdown_report(experiment),encoding="utf-8"); return path
