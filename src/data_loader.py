
import os
import requests
import pandas as pd
from io import BytesIO


def get_manifest():

    manifest_url = os.environ.get("OEIH_MANIFEST_URL")

    if not manifest_url:
        raise RuntimeError(
            "OEIH_MANIFEST_URL environment variable is missing."
        )

    response = requests.get(
        manifest_url,
        timeout=60
    )

    response.raise_for_status()

    return response.json()["files"]


def load_data(path):

    files = get_manifest()

    info = next(
        (file for file in files if file["path"] == path),
        None
    )

    if info is None:
        raise FileNotFoundError(
            f"Dataset not found: {path}"
        )

    response = requests.get(
        info["url"],
        timeout=60
    )

    response.raise_for_status()

    return pd.read_parquet(
        BytesIO(response.content)
    )
