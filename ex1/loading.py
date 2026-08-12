import sys
import importlib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def check_dependencies() -> bool:
    packages = {
        "pandas": "Data manipulation",
        "numpy": "Numerical computation",
        "matplotlib": "Visualization"
    }

    all_ok = True
    print("Checking dependencies:")

    for package, description in packages.items():
        try:
            mod = importlib.import_module(package)
            version = mod.__version__
            print(f"  [OK] {package} ({version}) - {description} ready")
        except ImportError:
            print(f"  [MISSING] {package} - {description} not found")
            all_ok = False

    return all_ok


def generate_matrix_data() -> np.ndarray:
    dados = np.random.randn(1000)
    return dados


def analyze_data(data: np.ndarray) -> pd.DataFrame:
    df = pd.DataFrame({"value": data})
    print(f"Processing {len(df)} data points...")
    print(f"Mean: {df['value'].mean():.2f}")
    print(f"Std Dev: {df['value'].std():.2f}")
    return df

def visualize_data(data: np.ndarray) -> None:
    plt.hist(data, bins=30)
    plt.title("Matrix Data Distribution")
    plt.xlabel("Value")
    plt.ylabel("Frequency")
    plt.savefig("matrix_analysis.png")
    print("Analysis complete!")
    print("Results saved to: matrix_analysis.png")

def main() -> None:
    if not check_dependencies():
        print("\nInstall missing dependencies with:")
        print("  pip install -r requirements.txt")
        print("  # or")
        print("  poetry install")
        sys.exit(1)

    print("\nAnalyzing Matrix data...")
    data = generate_matrix_data()
    df = analyze_data(data)
    print("Generating visualization...")
    visualize_data(data)


if __name__ == "__main__":
    main()
