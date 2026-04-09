# Ontario Election Party Swing Prediction

Machine Learning course project focused on predicting party-level vote swing using Ontario election data.

## Repository Scope

This repository intentionally tracks only:

- `Code/`
- `Data/`

All other files in the project root are ignored by `.gitignore`.

## Project Structure

### `Code/`

- `Party_Swing_Prediction_Models.ipynb` - main notebook for data preparation, modeling, and evaluation.
- `classification_vs_regression_reference.py` - quick reference comparing classification and regression workflows for the project context.
- `feature_definitions.csv` - feature descriptions used in modeling.
- `notebook_graphs_extracted/` - exported visual assets from notebook analysis.

### `Data/`

- `Candidates.CSV`
- `Election Information.CSV`
- `Parties.csv`
- `Poll Details.csv`
- `Rejected Ballots.csv`
- `Results.csv`
- `Ridings.csv`

## Objective

Build and compare machine learning models to estimate election vote swing as a regression task.

## Getting Started

1. Create and activate a Python virtual environment.
2. Install dependencies used in the notebook (for example: pandas, numpy, scikit-learn, matplotlib, seaborn, jupyter).
3. Open and run `Code/Party_Swing_Prediction_Models.ipynb`.

## Notes

- The notebook and dataset files can be large; this is expected for this project.
- If publishing publicly, verify that all data files are allowed to be redistributed.
