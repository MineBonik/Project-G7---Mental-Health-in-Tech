# Mental Health in Tech - Project G7

Authors: Chamini Lakshika Wickramarathna Dissanayake, Bohdan Fochuk
Introduction to Data Science (LTAT.02.002), University of Tartu, autumn 2026

## Motivation and goal
Mental health problems are common in tech, and whether someone seeks treatment is a factor of workplace culture as well as employer's support. 
Using seven OSMI surveys (2014, 2016-2021) we ask which factors predict whether a tech worker has sought treatment, as well as analyzing how employer support has changed over time.

## Data
| Wave | Source | Licence |
|---|---|---|
| 2014 | https://www.kaggle.com/datasets/osmi/mental-health-in-tech-survey | CC BY-SA 3.0 |
| 2016 | https://www.kaggle.com/datasets/osmi/mental-health-in-tech-2016 | CC BY-SA 4.0 |
| 2017-2021 | https://data.mendeley.com/datasets/mmnzx4w8cg/1 (yearly raw survey files) | CC BY 4.0 |

The raw files are in `data/raw/` (unchanged files, downloaded directly from the sources). Everything in `data/processed/` is created by the notebooks.

## Repository contents
| Path | Role in our project |
|---|---|
| `notebooks/01_DataExtractor.ipynb` | extracts the survey CSVs from the ZIP files |
| `notebooks/02a_clean_2014.ipynb` | cleans 2014 -> `clean_2014.csv` |
| `notebooks/02b_clean_2016_dataview.ipynb` | cleans 2016 -> `clean_2016.csv` |
| `notebooks/02c_clean_2017_2021.ipynb` | cleans 2017-2021 -> `clean_2017.csv` ... `clean_2021.csv` |
| `notebooks/03_merge.ipynb` | builds table A (2014-2021) and table B (2016-2021) |
| `notebooks/03b_merge_check_plots.ipynb` | plots answer shares per year |
| `notebooks/04_models.ipynb` | baseline + 3 models predicting `treatment` |
| `figures/poster/` | every chart on the poster, as SVG (vector) and PNG, made by `03b` and `04_models` |
| `figures/` | one extra figure (table B importance chart), made by `04_models` |
| `src/cleaning.py` | shared cleaning rules: gender groups, answer labels, scores, condition groups |
| `notebooks/archive/` | earlier 2017–2021 cleaning notebooks, replaced by 02c |

## How to reproduce
1. Install Python 3 with pandas, scikit-learn, matplotlib and Jupyter (we used Python 3.14, pandas 3.0, scikit-learn 1.9, matplotlib 3.11).
2. Clone the repository and open the `notebooks/` folder.
3. Run the notebooks in this order with "Restart & Run All":
   `01` -> `02a` -> `02b` -> `02c` -> `03_merge` -> `03b` -> `04_models`.

## Licensing
Code: MIT Licence (see `LICENSE`). The survey data is not ours (see the licences above); derived datasets in `data/processed/` are CC BY-SA 4.0.
