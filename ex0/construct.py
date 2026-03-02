#!/usr/bin/env python3

import sys
import os
import site


def print_matrix_status() -> None:
    def outside_matrix() -> None:
        print("MATRIX STATUS: You're still plugged in")
        print()
        print("Current Python:", sys.executable)
        print("Virtual Environment: None detected")
        print()
        print("WARNING: You're in the global environment!")
        print("The machines can see everything you install.")
        print()
        print("To enter the construct, run:")
        print("python -m venv matrix_env")
        print("source matrix_env/bin/activate # On Unix")
        print("matrix_env")
        print("Scripts")
        print("activate # On Windows")
        print()
        print("Then run this program again.")

    def inside_matrix() -> None:
        print("MATRIX STATUS: Welcome to the construct")
        print()
        print("Current Python:", sys.executable)
        print("Virtual Environment:", os.environ.get("VIRTUAL_ENV"))
        print("Environment Path:", sys.prefix)
        print()
        print("SUCCESS: You're in an isolated environment!")
        print("Safe to install packages without affecting the global system.")
        print()
        print("Package installation path:")
        print(site.getsitepackages()[0])

    # Compare the current environment with the base environment
    cur_path = sys.prefix
    base_path = sys.base_prefix
    if cur_path == base_path:
        outside_matrix()
    else:
        inside_matrix()


if __name__ == "__main__":
    print_matrix_status()
