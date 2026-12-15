import importlib

print("\nREAGENT STATUS: Loading reagents...")
print("\nChecking dependencies:")

module_descriptions = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
}

module_names = ("pandas", "numpy")

missing = False

for module_name, description in module_descriptions.items():
    try:
        package = importlib.import_module(module_name)
        print(f"[OK] {module_name} ({package.__version__}) - {description}")

    except ImportError:
        print(f"[MISSING] {module_name}")
        missing = True

if missing:
    print(f"\n'{module_names[0]}', '{module_names[1]}' are missing."
          f"\n\nTo install using pip, "
          "run this from the repository's root folder: ")
    print(" python3 -m pip install -r ex0/requirements.txt")
    print("\n\nTo install using Poetry, go into the ex0 dir and run:")
    print(" poetry install")

else:
    print("\npip vs Poetry:")
    print(" requirements.txt declares what to install; "
          "pip resolves it at install time.")
    print(" pyproject.toml declares the same constraints, "
          "and Poetry pins the resolved")
    print(" versions in poetry.lock so every install is identical.")
    print("\nAll reagents present and accounted for.")
