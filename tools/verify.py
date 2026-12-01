"""Checks the paper's numbers against the raw data in one go.

    python3 tools/verify.py [results/milestone2] [out_dir]

1. checks the SHA-256 checksum of every raw file in the results folder
2. recomputes Table 2, Table 3 and the revision numbers (tools/paper_numbers.py)
   and compares them line by line with verification/paper_numbers.expected.md
3. redraws Figures 4 to 9 (tools/paper_figures.py) and checks that all six exist

Prints PASS or FAIL for each step and exits with 1 if one fails.
"""
import difflib
import hashlib
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else REPO / "results" / "milestone2"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else REPO / "reproduced"
EXPECTED = REPO / "verification" / "paper_numbers.expected.md"
FIGURES = ["fig4_activation_cdf.png", "fig5_bursts.png", "fig6_catalog.png",
           "fig7_first_query.png", "fig8_memory.png", "fig9_pool_replay.png"]


def check_sums():
    bad, n = [], 0
    for line in (ROOT / "SHA256SUMS").read_text().splitlines():
        if not line.strip():
            continue
        digest, name = line.split(maxsplit=1)
        name = name.lstrip("*")
        n += 1
        data = (ROOT / name).read_bytes()
        # a Windows checkout may turn LF into CRLF in text files, so also try the LF form
        if digest not in (hashlib.sha256(data).hexdigest(), hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest()):
            bad.append(name)
    return not bad, f"{n - len(bad)} of {n} raw files match SHA256SUMS" + (f", changed: {bad}" if bad else "")


def check_numbers():
    OUT.mkdir(parents=True, exist_ok=True)
    got = subprocess.run([sys.executable, str(REPO / "tools" / "paper_numbers.py"), str(ROOT)],
                         check=True, capture_output=True, text=True).stdout
    got = got.replace(str(ROOT), "results/milestone2")
    (OUT / "paper_numbers.md").write_text(got)
    want = EXPECTED.read_text()
    if got == want:
        return True, f"paper_numbers.md matches {EXPECTED.relative_to(REPO)} exactly"
    diff = "".join(difflib.unified_diff(want.splitlines(True), got.splitlines(True), "expected", "reproduced", n=0))
    return False, "numbers differ from the paper:\n" + diff


def check_figures():
    fig_dir = OUT / "paper_figures"
    subprocess.run([sys.executable, str(REPO / "tools" / "paper_figures.py"), str(ROOT), str(fig_dir)],
                   check=True, capture_output=True, text=True)
    missing = [f for f in FIGURES if not (fig_dir / f).is_file() or (fig_dir / f).stat().st_size == 0]
    return not missing, f"{len(FIGURES) - len(missing)} of {len(FIGURES)} figures written to {fig_dir}" + (
        f", missing: {missing}" if missing else "")


def main():
    ok_all = True
    for name, step in [("checksums", check_sums), ("tables and numbers", check_numbers), ("figures", check_figures)]:
        ok, msg = step()
        ok_all &= ok
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: {msg}", flush=True)
    print("\nall checks passed" if ok_all else "\nsome checks failed, see above")
    sys.exit(0 if ok_all else 1)


if __name__ == "__main__":
    main()
