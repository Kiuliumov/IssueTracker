import subprocess
from pathlib import Path


def main():
    subprocess.run(
        ["docker", "compose", "up", "--build", "--remove-orphans"],
        cwd=Path(__file__).resolve().parent,
        check=True,
    )


if __name__ == "__main__":
    main()