#!/usr/bin/env python3
"""Memory of a desktop session, for the GNOME trial (gnome-trial.md).

One reading, after a reboot and a login, with no application open:

    sudo "$(command -v python3)" o2/session-memory.py <label>

It goes on by itself as a system service, so the terminal is closed at once,
in any way. It waits until five minutes after the login, takes three samples
ten seconds apart and appends the median to ~/gnome-trial-memory.jsonl. Its
messages are in `journalctl -u session-memory`.

    python3 o2/session-memory.py --quick <label>

An indicative reading, taken at once from an open terminal: no root, no
wait, no reboot. foot and the TUIOS client count as fixed. Without root the
system services are not seen, so compare «desktop» with «desktop».

    python3 o2/session-memory.py --table     the readings so far
    python3 o2/session-memory.py --test      try it now: no root, no wait,
                                             nothing written, partial figures

It only reads /proc, loginctl and the kernel's counters.
"""

import argparse
import json
import os
import pwd
import re
import statistics
import subprocess
import sys
import time
from collections import defaultdict
from pathlib import Path

WAIT = 300  # seconds after the login
LATE = 120  # beyond the wait by this much, the reading is flagged
SAMPLES, PAUSE = 3, 10
MIB = 1024  # /proc counts in KiB

# Always on, whatever the desktop: counted apart.
FIXED = re.compile(r"^(tuios|rclone-mount|syncthing|amuled|presentazione|pressione-)")
# An application left open spoils the reading.
TERMINAL = {"foot", "tuios"}
APPS = re.compile(r"chrom|firefox|^foot$|nautilus|^gnome-control|cosmic-(files|edit|settings|player)$")


def read(path):
    try:
        return Path(path).read_text(errors="replace")
    except OSError:
        return ""


def running_desktop():
    """The desktop by its compositor: under GDM, loginctl leaves it empty."""
    names = {read(p).strip().strip(".") for p in Path("/proc").glob("[0-9]*/comm")}
    for start, desktop in (("gnome-shell", "GNOME"), ("cosmic-comp", "COSMIC")):
        if any(n.startswith(start) for n in names):
            return desktop
    return "?"


def seat_session():
    """The user's graphical session: id, user, desktop, login time."""
    ids = subprocess.run(
        ["loginctl", "list-sessions", "--no-legend"],
        capture_output=True, text=True, check=True,
    ).stdout.split("\n")
    for line in filter(None, ids):
        out = subprocess.run(
            ["loginctl", "show-session", line.split()[0]],
            capture_output=True, text=True,
        ).stdout
        s = dict(row.split("=", 1) for row in out.splitlines() if "=" in row)
        if s.get("Class") == "user" and s.get("Type") in ("wayland", "x11"):
            return {
                "id": s["Id"],
                "uid": int(s["User"]),
                "desktop": s.get("Desktop") or running_desktop(),
                "login": int(s["TimestampMonotonic"]) / 1e6,
            }
    sys.exit("No graphical session found: log in to the desktop first.")


def own_processes():
    """This script and its ancestors (sudo, the shell)."""
    pids, pid = set(), os.getpid()
    while pid > 1:
        pids.add(pid)
        found = re.search(r"^PPid:\s+(\d+)", read(f"/proc/{pid}/status"), re.M)
        pid = int(found[1]) if found else 0
    return pids


def group_of(cgroup, session):
    """fixed, desktop, system or other, with the unit that holds the process."""
    parts = [p for p in cgroup.split("/") if p]
    units = [p for p in parts if p.endswith((".service", ".scope"))]
    unit = units[-1] if units else (parts[-1] if parts else "/")
    if FIXED.match(unit):
        return "fixed", unit
    if f"user-{session['uid']}.slice" in parts:
        if unit.startswith("session-") and unit != f"session-{session['id']}.scope":
            return "other", unit
        return "desktop", unit
    return ("other" if "user.slice" in parts else "system"), unit


def sample(session, skip, quick=False):
    groups, units = defaultdict(int), defaultdict(int)
    gpu, apps, unreadable = {}, set(), 0
    for proc in Path("/proc").iterdir():
        if not proc.name.isdigit() or int(proc.name) in skip:
            continue
        if not read(proc / "cmdline"):
            continue  # kernel threads and processes already gone
        group, unit = group_of(read(proc / "cgroup").strip().removeprefix("0::"), session)
        pss = re.search(r"^Pss:\s+(\d+)", read(proc / "smaps_rollup"), re.M)
        if not pss:
            unreadable += 1
            continue
        # A wrapped program is called .name-wrapped, cut at 15 characters.
        name = re.sub(r"^\.|-w(r(a(p(p(ed?)?)?)?)?)?$", "", read(proc / "comm").strip())
        if quick and name in TERMINAL:
            group, unit = "fixed", name
        groups[group] += int(pss[1])
        units[f"{group}  {unit}"] += int(pss[1])
        if group == "desktop" and APPS.search(name):
            apps.add(name)
        # Graphics memory: one client can hold several descriptors.
        try:
            infos = list((proc / "fdinfo").iterdir())
        except OSError:
            infos = []
        for info in infos:
            text = read(info)
            client = re.search(r"^drm-client-id:\s+(\d+)", text, re.M)
            if client and group != "fixed":
                gpu[client[1]] = sum(
                    int(n) for n in re.findall(r"^drm-resident-\S+:\s+(\d+) KiB", text, re.M)
                )
    mem = {k: int(v) for k, v in re.findall(r"^(\w+):\s+(\d+)", read("/proc/meminfo"), re.M)}
    return {
        "desktop": groups["desktop"] / MIB,
        "system": groups["system"] / MIB,
        "fixed": groups["fixed"] / MIB,
        "other": groups["other"] / MIB,
        "gpu": sum(gpu.values()) / MIB,
        "used": (mem["MemTotal"] - mem["MemAvailable"]) / MIB,
        "swap": (mem["SwapTotal"] - mem["SwapFree"]) / MIB,
    }, units, apps, unreadable


def detach(user, label):
    """Go on as a system service, which no closed pane or window stops."""
    done = subprocess.run([
        "systemd-run", "--quiet", "--collect", "--unit=session-memory",
        f"--setenv=SUDO_USER={user}", f"--setenv=PATH={os.environ['PATH']}",
        sys.executable, "-u", os.path.abspath(__file__), "--detached", label,
    ])
    if done.returncode:
        sys.exit("Not started: is another reading already running?")


def table(path):
    rows = [json.loads(line) for line in read(path).splitlines() if line.strip()]
    if not rows:
        sys.exit(f"No reading in {path}.")
    cases = defaultdict(list)
    print("MiB; «used» is MemTotal - MemAvailable\n")
    head = ["desktop", "system", "fixed", "gpu", "used"]
    print(f"{'when':17}{'case':32}" + "".join(f"{h:>9}" for h in head) + "  notes")
    for r in rows:
        case = f"{r['label']} ({r['session']})"
        print(f"{r['when'][:16]:17}{case:32}"
              + "".join(f"{r['mib'][h]:9.0f}" for h in head) + "  " + "; ".join(r["warnings"]))
        if not r["warnings"]:
            cases[case].append(r["mib"])
    print("\nValid readings by case, mean (min-max):")
    for case, found in cases.items():
        print(f"  {case}, {len(found)}: " + ", ".join(
            f"{h} {statistics.mean(v):.0f} ({min(v):.0f}-{max(v):.0f})"
            for h in ("desktop", "system", "gpu", "used") for v in [[m[h] for m in found]]))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("label", nargs="?", help="cosmic-alone, or gnome-alone")
    ap.add_argument("--table", action="store_true")
    ap.add_argument("--test", action="store_true")
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--detached", action="store_true", help=argparse.SUPPRESS)
    args = ap.parse_args()

    user = os.environ.get("SUDO_USER") or pwd.getpwuid(os.getuid()).pw_name
    who = pwd.getpwnam(user)
    out = Path(who.pw_dir) / "gnome-trial-memory.jsonl"
    if args.table:
        return table(out)
    if args.quick and not args.label:
        ap.error("--quick needs a label")
    if not (args.test or args.quick) and (os.geteuid() != 0 or not args.label):
        ap.error("a reading needs a label and sudo; to try the script, --test")

    session, warnings = seat_session(), []
    if not (args.test or args.quick or args.detached):
        detach(user, args.label)
        ready = max(0, session["login"] + WAIT - time.monotonic()) + SAMPLES * PAUSE
        return print(f"Started. Close this terminal now; reading done in {ready / 60:.0f} "
                     "minutes or so, then see --table.")
    boot = read("/proc/sys/kernel/random/boot_id").strip()
    if args.detached:
        if boot in read(out):
            warnings.append("second reading of this boot")
        left = session["login"] + WAIT - time.monotonic()
        if left < -LATE:
            warnings.append(f"late: {WAIT - left:.0f} s after the login")
        if left > 0:
            print(f"{session['desktop']}: reading in {left:.0f} s.")
            time.sleep(left)
        # The session may have changed during the wait.
        if seat_session()["id"] != session["id"]:
            sys.exit("The session changed during the wait: no reading.")

    skip, samples = own_processes(), []
    for n in range(1 if args.test else SAMPLES):
        if n:
            time.sleep(PAUSE)
        samples.append(sample(session, skip, args.quick))
    mib = {k: round(statistics.median(s[0][k] for s in samples), 1) for k in samples[0][0]}
    _, units, apps, unreadable = samples[-1]
    if apps := set().union(*(s[2] for s in samples)):
        warnings.append("open: " + ", ".join(sorted(apps)))
    if mib["swap"] > 1:
        warnings.append(f"swap in use: {mib['swap']:.0f} MiB")
    if unreadable and not args.quick:
        warnings.append(f"{unreadable} processes not readable")

    result = {
        "when": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "label": (args.label or "test") + (", quick" if args.quick else ""),
        "session": session["desktop"],
        "after_login_s": round(time.monotonic() - session["login"]),
        "boot": boot,
        "system": os.path.realpath("/run/current-system"),
        "mib": mib,
        "warnings": warnings,
        "units_mib": {u: round(v / MIB, 1) for u, v in sorted(units.items(), key=lambda x: -x[1])},
    }
    print(f"\n{result['label']}, session {result['session']}, "
          f"{result['after_login_s']} s after the login (MiB)")
    for key, value in mib.items():
        print(f"  {key:8}{value:9.1f}")
    print("Largest units outside the fixed services:")
    shown = [(u, v) for u, v in result["units_mib"].items() if not u.startswith("fixed")]
    for unit, value in shown[:15]:
        print(f"  {value:8.1f}  {unit}")
    for warning in warnings:
        print(f"WARNING: {warning}")
    if args.test:
        return print("Test: nothing written.")
    with out.open("a") as f:
        f.write(json.dumps(result) + "\n")
    if os.geteuid() == 0:
        os.chown(out, who.pw_uid, who.pw_gid)
    print(f"Added to {out}")


if __name__ == "__main__":
    main()
