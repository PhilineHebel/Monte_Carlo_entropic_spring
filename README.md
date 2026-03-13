# Entropic Spring — Rediscover Hooke’s Law with Monte Carlo
This is the repository from Lena Emily Linsner, Martin Cloven & Marie-Philine Hebel.

In this project, a simple one-dimensional simulation of a rubber band is build using Monte Carlo methods.  
Topics such as microstates, entropy, reweighting, and direct sampling are explored. It is shown how Hooke’s law emerges from statistical physics.

---

## What’s in this repo

- `assignment.pdf` — the full project description (including all theory, tasks, and instructions).
- `classes.py` — implementation of the `Link`, `RubberBand` and `CorrelatedRubberBand` classes.
- `Task1_unbiased.py` — Task 1, generating unbiased distribution of Rubber Band lengths.
  - theoretical distribution.
  - length distribution histogram setup.
  - generating unbiased_RubberBandLengths.txt file, where Monte Carlo generated lengths are saved.
- `Task2_weighted.py` — applying weights to unbiased distribution, to simulate applied forces.
  - implementation of weighting function.
  - effective sample size ($\mu_{eff}$) function.
- `Task3_directF.py` — generating biased distributions when direct forces are applied.
  - probability function for positive link 
  - calculating the mean extention
  - standard deviation
  - theoretical mean extention function
  - generating Monte Carlo samples for various forces & saving them as `Lengths_force_{force}.txt`
  - linear fit (Hooke's law)
  - generating biased Monte Carlo samples of type `CorrelatedRubberBand` and saving lengths and $s_i$ in `/CorrelatedRubberBand` as `Lengths_force_{force:.3f}.txt` and `S_force_{force:.3f}.txt`, respectively
- `plotting.py` — all the plots are generated 
- `main.py` — Running the project.
- `/plots` — all generated plots are saved here
- `/RubberBandLengths` — *appears after first run* , all rubber band lengths .txt files are saved here
- `/CorrelatedRubberBand` — *appears after first run* , all correlated rubber band lengths and $s_i$ .txt files are saved here
- `requirements.txt` — minimal Python deps (numpy, matplotlib, etc.).
- `Documentation.md` — explaining the approach and documenting the results

---
## Set up the python environment
In the terminal run:
```bash
python -m venv .venv 
source .venv/bin/activate 
pip install -r requirements.txt
```
---

## Running the project
In the terminal run:
```bash
python main.py [--NoPlots]
```
In the first run all the .txt files with lengths will be generated. \
If the files already exist, they will not be generated again. \
By adding the `--NoPlots` flag one can turn off the generation of plots. 

--- 