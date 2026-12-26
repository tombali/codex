"""Rebuild the database and website and run the checks, printing only what matters.

    python pipeline/build.py [--no-web] [--full]

Runs 02_build_db, check_dates, 02_build_db again if check_dates changed its lists (so new date
differences are flagged), validate and web/build_web; the last two only read the database and run
side by side. The whole output is kept in db/build.log; --full prints it too.
"""
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOG = ROOT / "db" / "build.log"


def run(script, log):
    start = time.time()
    done = subprocess.run([sys.executable, str(ROOT / script)], cwd=ROOT, capture_output=True,
                          encoding="utf-8", errors="replace", env={**__import__("os").environ, "PYTHONUTF8": "1"})
    log.append(f"===== {script} ({time.time() - start:.0f} s)\n{done.stdout}{done.stderr}")
    if done.returncode:
        LOG.write_text("\n".join(log), encoding="utf-8")
        print(f"FAILED: {script}\n" + (done.stderr or done.stdout)[-1500:])
        raise SystemExit(1)
    return done.stdout


def date_lists():
    return {p.name: p.read_bytes() for p in (ROOT / "data" / "review").glob("dates_vol*.csv")}


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    log = []
    built = run("pipeline/02_build_db.py", log)
    before = date_lists()
    dates = run("pipeline/check_dates.py", log)
    if date_lists() != before:            # the build reads these lists; unchanged, it would only repeat itself
        built = run("pipeline/02_build_db.py", log)
    with ThreadPoolExecutor(1) as pool:
        checking = pool.submit(run, "pipeline/validate.py", log)
        web = "" if "--no-web" in sys.argv else run("web/build_web.py", log)
        checks = checking.result()
    LOG.write_text("\n".join(log), encoding="utf-8")
    if "--full" in sys.argv:
        print("\n".join(log))

    count = dict(re.findall(r"(?m)^([^:\n]+): (\d+)$", built))
    print("documents {documents}, places named {place mentions} (mapped {place mentions located}), "
          "open flags {open flags, high} high / {open flags, low} low".format_map(count))
    problems = []
    if count.get("foreign key errors") != "0":
        problems.append(f"foreign key errors: {count.get('foreign key errors')}")
    problems += [line for line in built.splitlines() if line.startswith("MISSING DATA")]
    for line in checks.splitlines():
        lost = re.match(r"(.+): \d+ quotations, not found in the text: (\[.+\])", line)
        if lost and lost.group(2) != "[]":
            problems.append(f"quotations lost ({lost.group(1)}): {lost.group(2)[:400]}")
        if line.startswith("summaries:") and not line.endswith("missing: []; charter text changed since: []"):
            problems.append(line[:500])
        if line.startswith("charter links:") and not line.endswith(
                "dated before their target: []; double printings with two dates: []"):
            problems.append(line[:500])
        if line.startswith(("flags without wording", "flags open on")) and not line.endswith(": []"):
            problems.append(line[:500])
        if re.match(r"\s+(duplicate numbers [1-9]|missing numbers [1-9])", line):
            problems.append(line.strip())
    for volume, found in re.findall(r"volume (\d+): \{(.*?)\}", dates):
        differs = re.search(r"'differs': (\d+)", found)
        print(f"vol. {volume}: dates differing from the text: {differs.group(1) if differs else 0} (see data/review)")
    for line in checks.splitlines():
        if line.startswith("footnotes with a run of Latin"):
            print(line)
    if web:
        print(web.strip().splitlines()[-1])
    print("PROBLEMS:\n  " + "\n  ".join(problems) if problems else "checks passed")
    raise SystemExit(1 if problems else 0)


if __name__ == "__main__":
    main()
