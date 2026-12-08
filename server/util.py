import json
import pickle
from pathlib import Path
import numpy as np

ROOT_DIR = Path(__file__).resolve().parent.parent
ARTIFACTS_DIR = ROOT_DIR / "artifacts"
__locations = None
__data_columns = None
__model = None

def load_saved_artifacts():
    global __data_columns, __locations, __model
    columns_path = ARTIFACTS_DIR / "columns.json"
    model_path = ARTIFACTS_DIR / "banglore_home_prices_model.pickle"
    with columns_path.open("r", encoding="utf-8") as f:
        __data_columns = json.load(f)["data_columns"]
    __locations = __data_columns[3:]
    with model_path.open("rb") as f:
        __model = pickle.load(f)
    print(f"Loaded model and {len(__locations)} locations")

def get_estimated_price(location, sqft, bhk, bath):
    if __model is None or __data_columns is None:
        load_saved_artifacts()
    normalized_location = location.strip().lower()
    try:
        loc_index = __data_columns.index(normalized_location)
    except ValueError:
        raise ValueError("Selected location is not supported by this model.")
    x = np.zeros(len(__data_columns))
    x[0], x[1], x[2] = float(sqft), int(bath), int(bhk)
    x[loc_index] = 1
    return round(float(__model.predict(x.reshape(1, -1))[0]), 2)

def get_location_names():
    if __locations is None:
        load_saved_artifacts()
    return __locations

def get_data_columns():
    if __data_columns is None:
        load_saved_artifacts()
    return __data_columns
