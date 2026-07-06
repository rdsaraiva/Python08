import sys
import importlib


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

def show_install_instructions() -> None:
    print("\nMissing dependencies detected!")
    print("\nTo install with pip:")
    print("  pip install -r requirements.txt")
    print("\nTo install with Poetry:")
    print(poetry install")

