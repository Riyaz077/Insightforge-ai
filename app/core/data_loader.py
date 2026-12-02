import io
import pandas as pd
from app.core.config import MAX_UPLOAD_MB

SUPPORTED = {"csv", "tsv", "txt", "xlsx", "xls", "json", "parquet"}

class DataLoadError(Exception):
    pass

def load_uploaded_file(upload):
    if upload is None:
        raise DataLoadError("No file selected.")
    if upload.size > MAX_UPLOAD_MB * 1024 * 1024:
        raise DataLoadError(f"File exceeds the {MAX_UPLOAD_MB} MB limit.")
    extension = upload.name.lower().split(".")[-1]
    if extension not in SUPPORTED:
        raise DataLoadError(f"Unsupported format: .{extension}")
    buffer = io.BytesIO(upload.getvalue())
    try:
        if extension in {"csv", "txt"}:
            df = pd.read_csv(buffer)
        elif extension == "tsv":
            df = pd.read_csv(buffer, sep="\t")
        elif extension in {"xlsx", "xls"}:
            df = pd.read_excel(buffer)
        elif extension == "json":
            df = pd.read_json(buffer)
        else:
            df = pd.read_parquet(buffer)
    except Exception as exc:
        raise DataLoadError(f"Could not parse the file: {exc}") from exc
    if df.empty:
        raise DataLoadError("The dataset contains no rows.")
    df.columns = [str(column).strip() for column in df.columns]
    return df.loc[:, ~df.columns.duplicated()], upload.name

def prepare_dataset(df):
    df = df.copy()
    for column in df.columns:
        converted = pd.to_datetime(df[column], errors="coerce", format="mixed")
        if converted.notna().mean() > 0.8 and df[column].astype(str).str.contains(r"\d{4}", na=False).any():
            df[column] = converted
    return df
