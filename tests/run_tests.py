import subprocess
import sys
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
ROOT_DIR = TESTS_DIR.parent
VOLE_SCRIPT = ROOT_DIR / "vole.py"


def main() -> int:
    test_files = sorted(TESTS_DIR.glob("test_*.txt"))
    if not test_files:
        print("Test dosyasi bulunamadi.")
        return 1

    passed = 0
    failed = 0

    for prog in test_files:
        expected_file = prog.with_suffix(".expected")
        if not expected_file.exists():
            print(f"[ATLANDI] {prog.name}: .expected dosyasi yok")
            failed += 1
            continue

        result = subprocess.run(
            [sys.executable, str(VOLE_SCRIPT), str(prog)],
            capture_output=True,
            text=True,
        )
        actual = result.stdout.strip()
        expected = expected_file.read_text(encoding="utf-8").strip()

        if actual == expected:
            print(f"[GECTI] {prog.name}")
            passed += 1
        else:
            print(f"[KALDI] {prog.name}")
            print("  Beklenen:\n" + expected)
            print("  Gelen:\n" + actual)
            failed += 1

    print(f"\nOzet: {passed} gecti, {failed} kaldi")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())