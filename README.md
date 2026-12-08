# ICOVP 2027: 3D sound transmission through a thin elastic partition with PINNs

Code of the paper *Three-Dimensional Acoustic Transmission Through Thin Elastic Partitions Using
Physics-Informed Neural Networks: Comparison with Finite Element Simulations* (ICOVP 2027).

A physics-informed neural network (DeepXDE, PyTorch), trained without data, solves the transmission
of a normally incident plane wave through a clamped 3 mm elastomer plate between two air cavities
in a rigid duct (1.98 m x 0.50 m, cavities 0.50 m deep). The pressure obeys the Helmholtz equation
in each cavity and the plate obeys the Kirchhoff plate equation. The results are compared with
ANSYS harmonic acoustic simulations and with a semi-analytical coupled thin-plate solution.

## Files

| File | Content |
|---|---|
| `ICOVP_2027_VibrationPINN_3D_v2.ipynb` | Model notebook: one experiment at one frequency (choose it in Cell 3, then *Run all*) |
| `ICOVP_2027_frequency_sweep.ipynb` | Runs the experiment of the paper in a loop over the chosen frequencies |
| `run_nb.py` | Runs the model notebook headless with a preset and configuration overrides |
| `ansys/export_pinn_nodes.mac` | APDL macro: nodal solution of the ANSYS run at one frequency, as CSV |
| `ansys/export_pinn_nodes_loop.mac` | Same, for a list of substeps without solving again |
| `requirements.txt` | Python packages |

## Frequency sweep

Open `ICOVP_2027_frequency_sweep.ipynb`, set the frequencies and the sampling in Cell 2 and run all
cells. For each frequency it trains `E1_rigid` (one-way coupling) and then `E2_clamped` (coupled
problem) warm-started from it. The paper uses the substeps k = 10, 14, 33, 43 and 51 of the ANSYS
run `HARFRQ,1,50` / `NSUB,51` (f = 1 + 49k/51 Hz) and the refined sampling. Finished stages are
skipped when the notebook is run again. `QUICK_TEST = True` checks the setup in a few minutes.

Each frequency takes about 4 to 4.5 h on an Apple M3 Max (MPS, float32). On CUDA the default
precision is float64; set `PRECISION = "float32"` on GPUs with slow float64 (T4, L4).

The outputs go to `sweep_<sampling>/runs/<run name>/` (metrics, loss history, figures and model
weights) and `sweep_<sampling>/sweep_summary.csv`.

## ANSYS reference

The FEM comparison needs the nodal export of each frequency in `ansys_data/pinn_nodes_k<k>.csv`.
Run `ansys/export_pinn_nodes_loop.mac` on the harmonic result (instructions in its header). Each
file has about 270 MB and is not in the repository. Without it the notebooks compare only with the
thin-plate solution, which is computed and cached in `refs/`.

## Installation

```bash
pip install -r requirements.txt
```

On Google Colab the first cell of each notebook installs DeepXDE.
