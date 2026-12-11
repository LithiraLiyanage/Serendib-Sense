import argparse
import os

from getpass import getpass
from pathlib import Path

from huggingface_hub import HfApi, snapshot_download


# PROJECT CONFIGURATION

BASE_DIR = Path(__file__).resolve().parents[1]

MODEL_DIR = BASE_DIR / "models"

REPO_ID = "lithira26/serendib-sense-models"

REVISION = "1feca72b1b22f383d8cdd80cbebc86a5df5c3f65"


# REQUIRED MODEL ARTIFACTS

REQUIRED_FILES = [
    "best_model.joblib",
    "optimized_model.joblib",
    "transformer/config.json",
    "transformer/model.safetensors",
    "transformer/tokenizer.json",
    "transformer/tokenizer_config.json",
]


def download_models(output_dir, token, check_only=False):

    print("=" * 65)
    print("SERENDIB SENSE AI - CLOUD MODEL ENGINE")
    print("=" * 65)

    print(f"\nRepository: {REPO_ID}")
    print(f"Revision: {REVISION}")

    # VERIFY REMOTE MODEL FILES

    print("\nChecking cloud model repository...")

    api = HfApi()

    remote_files = api.list_repo_files(
        repo_id=REPO_ID,
        repo_type="model",
        revision=REVISION,
        token=token,
    )

    for filename in REQUIRED_FILES:

        if filename not in remote_files:

            raise FileNotFoundError(
                f"Missing cloud artifact: {filename}"
            )

        print(f"[OK] {filename}")

    print("\nCloud repository verification successful!")

    if check_only:

        print("\nCHECK COMPLETED SUCCESSFULLY!")
        return

    # DOWNLOAD MODEL ARTIFACTS

    output_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    print("\nDownloading AI models...")

    snapshot_download(
        repo_id=REPO_ID,
        repo_type="model",
        revision=REVISION,
        local_dir=output_dir,
        token=token,
        allow_patterns=REQUIRED_FILES,
        max_workers=2,
    )

    # VERIFY DOWNLOADED FILES

    print("\nVerifying downloaded artifacts...")

    total_size = 0

    for filename in REQUIRED_FILES:

        file_path = output_dir / filename

        if not file_path.is_file():

            raise FileNotFoundError(
                f"Missing local artifact: {filename}"
            )

        size = file_path.stat().st_size

        if size == 0:

            raise ValueError(
                f"Empty model artifact: {filename}"
            )

        total_size += size

        size_mb = size / (1024 ** 2)

        print(
            f"[OK] {filename} "
            f"({size_mb:.4f} MiB)"
        )

    print(
        f"\nTotal size: "
        f"{total_size / (1024 ** 2):.2f} MiB"
    )

    print(f"Saved location: {output_dir}")

    print("\n" + "=" * 65)
    print("ALL AI MODELS DOWNLOADED SUCCESSFULLY!")
    print("=" * 65)


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--check-only",
        action="store_true",
    )

    parser.add_argument(
        "--prompt-token",
        action="store_true",
    )

    parser.add_argument(
        "--output-dir",
        type=Path,
        default=MODEL_DIR,
    )

    args = parser.parse_args()

    token = os.environ.get("HF_TOKEN")

    if args.prompt_token:

        token = getpass(
            "Enter your Hugging Face read-only token: "
        ).strip()

    if not token:

        raise RuntimeError(
            "HF_TOKEN is required. "
            "Use --prompt-token for local testing."
        )

    download_models(
        output_dir=args.output_dir,
        token=token,
        check_only=args.check_only,
    )


if __name__ == "__main__":

    main()