import numpy as np
from scipy.interpolate import UnivariateSpline

def polynomial_model(x, y, degree=4):
    coeffs = np.polyfit(x, y, degree)
    return np.poly1d(coeffs), coeffs

def spline_model(x, y, smoothing=1):
    return UnivariateSpline(x, y, s=smoothing)

def compute_derivative(x, model):
    return np.gradient(model(x), x)

def detect_peak(x, y):
    idx = np.argmax(y)
    return x[idx], y[idx]

def integrate_response(x, y):
    return np.trapz(y, x)
