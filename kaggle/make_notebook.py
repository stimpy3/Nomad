"""Builds kaggle/nomad_memory.ipynb with the current project scripts inside it.

Run:  .\.venv\Scripts\python.exe kaggle/make_notebook.py
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = ["crafter_env.py", "random_agent.py", "train_ppo.py", "report.py"]


def code(text):
    return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [],
            "source": text.splitlines(keepends=True)}


def note(text):
    return {"cell_type": "markdown", "metadata": {}, "source": text.splitlines(keepends=True)}


cells = [
    note("# Nomad: does memory help PPO?\n\n"
         "Before running: set Accelerator to **GPU T4 x2** and turn **Internet on**.\n\n"
         "Then use **Save Version > Save & Run All** so it keeps running with the browser closed."),
    code("!pip install -q crafter stable-baselines3==2.9.2 sb3-contrib==2.9.2"),
]
cells += [code(f"%%writefile {name}\n" + (ROOT / name).read_text(encoding="utf-8")) for name in FILES]
cells += [
    note("## Which runs to do\n\n"
         "Each entry is (method, seed). Today: memory, seed 0.\n\n"
         "Repeats: add seeds 1 and 2 for **both** methods, one or two runs per session."),
    code('RUNS = [("memory", 0)]\n# RUNS = [("plain", 0), ("memory", 1)]\n'
         '# RUNS = [("plain", 1), ("memory", 2)]\n# RUNS = [("plain", 2)]'),
    note("## Short speed check (a few minutes)"),
    code("!python train_ppo.py --name speed_check --memory --steps 30000 --eval-games 2"),
    note("## Full runs (1 million steps each)"),
    code('for method, seed in RUNS:\n'
         '    name = f"{method}_seed{seed}"\n'
         '    flag = "--memory" if method == "memory" else ""\n'
         '    !python train_ppo.py --name {name} --seed {seed} --steps 1000000 --eval-games 100 {flag}\n'
         '    !python report.py results/{name}\n'
         '    !zip -qr nomad_results.zip results'),
]

notebook = {"cells": cells, "nbformat": 4, "nbformat_minor": 5,
            "metadata": {"kernelspec": {"name": "python3", "display_name": "Python 3",
                                        "language": "python"}}}
out = ROOT / "kaggle" / "nomad_memory.ipynb"
out.write_text(json.dumps(notebook, indent=1), encoding="utf-8")
print("Wrote", out.relative_to(ROOT))
