from pathlib import Path

def list_modules():
    mod_dir = Path(__file__).parent
    modules = []

    for file in mod_dir.iterdir():
        if (
            file.is_file()
            and file.suffix == ".py"
            and not file.name.startswith("_")
            and file.name != "__init__.py"
        ):
            modules.append(file.stem)

    return modules


ALL_MODULES = frozenset(sorted(list_modules()))
