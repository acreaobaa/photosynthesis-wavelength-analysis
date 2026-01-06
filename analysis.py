from utils import load_and_validate_data
from modeling import *
from visualization import *
import os

DATA_PATH = "../data/photosynthesis_data.csv"
FIG_DIR = "../figures"
RES_DIR = "../results"

os.makedirs(FIG_DIR, exist_ok=True)
os.makedirs(RES_DIR, exist_ok=True)

data = load_and_validate_data(DATA_PATH)
x = data["wavelength_nm"].values
y = data["rate"].values

model, coeffs = polynomial_model(x, y)
spline = spline_model(x, y)
deriv = compute_derivative(x, model)

plot_raw_and_model(x, y, model, spline, f"{FIG_DIR}/model.png")
plot_derivative(x, deriv, f"{FIG_DIR}/derivative.png")

with open(f"{RES_DIR}/summary.txt", "w") as f:
    f.write(f"Peak wavelength: {detect_peak(x,y)[0]} nm\n")
    f.write(f"Integrated response: {integrate_response(x,y):.2f}")
