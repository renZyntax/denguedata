"""
Datasets registry for denguedata.
"""
DATASETS = {
    "bangladesh_dengue": {
        "Filename": "bangladesh_dengue.csv",
        "Original name": "dataset.csv",
        "Source": "Kaggle (https://www.kaggle.com/)",
        "URL": "https://www.kaggle.com/datasets/kawsarahmad/dengue-dataset-bangladesh",
        "License": "CC BY 4.0",
        "Description": "Survey dataset on dengue fever prevalence and clinical characteristics in the Dhaka region of Bangladesh."
    },

    "philippines_dengue": {
        "Filename": "philippines_dengue.csv",
        "Original name": "ph_dengue_cases2016-2020.csv",
        "Source": "Kaggle (https://www.kaggle.com/)",
        "URL": "https://www.kaggle.com/datasets/vincentgupo/dengue-cases-in-the-philippines",
        "License": "CC0: Public Domain",
        "Description": "Regional dataset on recorded dengue cases and deaths in the Philippines (2016–2020)."
    },

        
}

__all__ = ["DATASETS"]