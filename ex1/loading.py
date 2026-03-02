#!/usr/bin/env python3

def main() -> None:
    print("=== pip vs poetry ===")
    print("Installing with pip")
    print("- pip install -r requirements.txt")
    print("- python3 loading.py")
    print("Installing with poetry")
    print("- poetry install")
    print("- poetry run python loading.py")
    print()

    print("LOADING STATUS: Loading programs...")
    print()

    print("Checking dependencies:")
    missing = []

    try:
        import pandas
        print(f"[OK] pandas ({pandas.__version__}) - Data manipulation ready")
    except ImportError:
        print("[FAILURE] pandas - Failed to import")
        missing.append("pandas")

    try:
        import requests
        print(f"[OK] requests ({requests.__version__}) - Network access ready")
    except ImportError:
        print("[FAILURE] requests - Failed to import")
        missing.append("requests")

    try:
        import matplotlib
        print(f"[OK] matplotlib ({matplotlib.__version__})"
              "- Visualization ready")
    except ImportError:
        print("[FAILURE] matplotlib - Failed to import")
        missing.append("matplotlib")

    try:
        import numpy
        print(f"[OK] numpy ({numpy.__version__}) - Caluculation ready")
    except ImportError:
        print("[FAILURE] numpy - Failed to import")
        missing.append("numpy")

    print()

    if missing:
        print("Missing dependencies:")
        print(*(i for i in missing))
        print()
        print("Run whichever you prefer:")
        print("pip install -r requirements.txt")
        print("poetry install")
        return

    print("Analyzing Matrix data...")
    # (id, name, age)
    user_data = [
        (1, "Alice", 25),
        (2, "Bob", 30),
        (3, "Charlie", 25)
    ]
    df = pandas.DataFrame(user_data, columns=["id", "name", "age"])
    print("Data Frame")
    print(df)
    print()

    print("Generating visualization...")
    print()
    import matplotlib.pyplot as plt
    import numpy as np
    import sys

    av = sys.argv
    x = np.arange(len(av))
    y = [len(i) for i in av]

    _, ax = plt.subplots()

    ax.bar(x, y, width=1, edgecolor="white", linewidth=0.7)

    plt.savefig("matrix_analysis.png")
    plt.show()

    print("Analysis complete!")
    print("Results saved to: matrix_analysis.png")


if __name__ == "__main__":
    main()
