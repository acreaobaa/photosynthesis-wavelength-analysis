import matplotlib.pyplot as plt
import numpy as np

def plot_raw_and_model(x, y, model, spline, save_path):
    xs = np.linspace(min(x), max(x), 500)
    plt.figure(figsize=(9,6))
    plt.scatter(x, y, label="Data")
    plt.plot(xs, model(xs), label="Polynomial")
    plt.plot(xs, spline(xs), '--', label="Spline")
    plt.legend()
    plt.savefig(save_path, dpi=300)
    plt.close()

def plot_derivative(x, derivative, save_path):
    plt.figure(figsize=(9,6))
    plt.plot(x, derivative)
    plt.savefig(save_path, dpi=300)
    plt.close()
