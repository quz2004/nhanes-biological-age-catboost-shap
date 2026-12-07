# ml-bio-age

An interpretable machine learning model of biological age.

## Install

```bash
git clone https://github.com/cck197/ml-bio-age.git
virtualenv venv -p python3
. venv/bin/activate
pip install -r requirements.txt
jupyter notebook
```

## Run

Point your web browser at the Jupyter notebook server running locally, e.g. `http://127.0.0.1:8888`, then run the notebooks in the directory `nbs/` in the order listed.

## Notebooks

The notebooks are organized into the following workflow:

| Notebook | Purpose |
|---|---|
| `01-download-preprocess.ipynb` | Download and preprocess the original data. |
| `02-train-test-explain.ipynb` | Train, test, evaluate, and interpret CatBoost models. |
| `03_Table_Figure_Generation.ipynb` | Generate manuscript tables and figures using pre-trained models. |

**Note:** Notebook 03 uses pre-trained models and previously generated analysis datasets. Model training and raw data preprocessing are not repeated.


## Modifications and Extensions

This repository is based on the original `ml-bio-age` project. The original project structure and relevant documentation have been retained. The code has been substantially modified and extended for the present study.

The modifications and extensions include:

- Adaptation and extension of the data preprocessing workflow.
- Development and evaluation of CatBoost-based machine learning models.
- Model interpretation and evaluation.
- Generation of tables and figures for the present study.
- Addition of pre-trained models and reproducibility materials.

The pre-trained models in `Trained_Models/` were developed for the present study and are provided as additional research materials. They are not included in the original project.

For details of the original project, please refer to the original publication and repository.

## License and Attribution

This project is based on the original `ml-bio-age` project, which is distributed under the GNU General Public License v3.0 (GPL-3.0).

The original license and copyright notices have been retained. Modifications and extensions made for the present study are documented in the relevant files.

Please refer to the `LICENSE` file for the full license terms.