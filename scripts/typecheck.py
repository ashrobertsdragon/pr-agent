import shutil
import subprocess
import sys


def main() -> None:
    """Run type checker."""
    ty = "ty" if shutil.which("ty") is not None else None
    mypy = "mypy" if shutil.which("mypy") is not None else None
    checker = ty or mypy

    cmd = ["uv", "run"] if shutil.which("uv") else []

    match checker:
        case "ty":
            print("ty found")
            cmd.extend(["ty", "check"])
        case "mypy":
            print("mypy found")
            cmd.extend(["mypy", "."])
        case _:
            print(
                "Error: No type checker installed.\n"
                "Install at least one of:\n"
                "  uv sync --group typecheck-ty\n"
                "  uv sync --group typecheck-mypy",
                file=sys.stderr,
            )
            sys.exit(1)
    print("Running type checker...")
    raise SystemExit(subprocess.call(cmd))


if __name__ == "__main__":
    main()
