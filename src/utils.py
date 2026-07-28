"""
Utility functions used throughout the project.
"""

from pathlib import Path


def validate_dataset(file_path: str) -> Path:
    """
    Check whether the dataset exists and is not empty.

    Parameters
    ----------
    file_path : str
        Path to the parquet file.

    Returns
    -------
    Path
        Path object if validation succeeds.

    Raises
    ------
    FileNotFoundError
        If the dataset does not exist.
    ValueError
        If the file exists but is empty.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found:\n{path}"
        )

    size_mb = path.stat().st_size / (1024 * 1024)

    if size_mb == 0:
        raise ValueError("Dataset is empty.")

    print("=" * 50)
    print("Dataset Validation Successful")
    print("=" * 50)
    print(f"Location : {path}")
    print(f"Size     : {size_mb:.2f} MB\n")

    return path