# Clinically interpretable biological age estimation with CatBoost and SHAP

This repository contains the manuscript, analysis code, and data documentation accompanying *Clinically Interpretable Biological Age Estimation Using CatBoost and SHAP with Continuous and Categorical Features from NHANES*, by Yanni Sun, Zheng Qu, Kevin Ren, and Zhanglin Lin Cui, submitted to F1000Research. The manuscript is in `paper/`, analysis notebooks and Python modules are in `code/`, and data provenance and checksums are in `data/`.

## Data and analysis

The repository documents the NHANES inputs and analysis workflow. To keep it compact, datasets, trained models, and large generated files are not stored here, and saved notebook outputs have been removed. See [data/README.md](data/README.md) for data provenance, checksums, expected input paths, and information about the model files needed for figure generation.

The analysis dataset, summary spreadsheet, and supplementary tables and figures are available in the [Zenodo data deposit](https://doi.org/10.5281/zenodo.24953587). Supplementary Table S1 describes the variables. A complete set of tabular values underlying all figures has not been identified, and the full workflow has not yet been reproduced from this repository.

## Code provenance and licensing

The supplied archive's original README is preserved in [code/ORIGINAL-README.md](code/ORIGINAL-README.md). It attributes this work to `cck197/ml-bio-age` and describes GPL-3.0 licensing, but the referenced upstream repository could not be accessed and the supplied archive contained no project LICENSE file. The authors need to verify provenance, retain all required copyright notices, and establish a valid open-source license before the journal's code-licensing requirement can be considered met. No license is being asserted here.

## Citation

The analysis code and manuscript materials in release v1.0.0 are archived at [https://doi.org/10.5281/zenodo.24953778](https://doi.org/10.5281/zenodo.24953778), corresponding to commit `4684c92`. The associated data and supplementary materials are archived at [https://doi.org/10.5281/zenodo.24953587](https://doi.org/10.5281/zenodo.24953587). NHANES data are from the [U.S. National Center for Health Statistics](https://wwwn.cdc.gov/nchs/nhanes/).
