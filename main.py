#!/usr/bin/env python3
"""Crypto Forensics Lab - unified command-line interface.

Launch the interactive menu:

    python3 main.py

Or use the scriptable commands:

    python3 main.py list
    python3 main.py info 13
    python3 main.py run 02
    python3 main.py run 00 -- --bits 71 --speed 150000000000
    python3 main.py search nonce
    python3 main.py suite quick --yes
    python3 main.py doctor

The individual experiments remain dependency-free. This launcher
uses Rich for its terminal interface when Rich is installed and
falls back to clean plain text when it is not:

    python3 -m pip install -r requirements.txt

All registered experiments are offline and use synthetic data,
test vectors, or wallets created by the lab itself. See ETHICS.md.
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import select
import subprocess
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, Sequence

ROOT = Path(__file__).resolve().parent
LAB_VERSION = "1.8.0"

try:  # Rich is an interface enhancement, not a lab dependency.
    from rich import box
    from rich.console import Console
    from rich.panel import Panel
    from rich.prompt import Confirm, Prompt
    from rich.table import Table
    from rich.text import Text

    RICH_AVAILABLE = True
except Exception:  # pragma: no cover - exercised by the fallback path
    box = None  # type: ignore[assignment]
    Console = None  # type: ignore[assignment]
    Panel = None  # type: ignore[assignment]
    Confirm = None  # type: ignore[assignment]
    Prompt = None  # type: ignore[assignment]
    Table = None  # type: ignore[assignment]
    Text = None  # type: ignore[assignment]
    RICH_AVAILABLE = False

console = Console() if RICH_AVAILABLE else None
FORCE_PLAIN = False


@dataclass(frozen=True)
class Experiment:
    """One runnable lab entry in the unified registry."""

    id: str
    title: str
    category: str
    description: str
    script: str
    runtime: str  # quick | medium | long | very long
    runtime_note: str
    tags: tuple[str, ...] = ()
    companion_of: str | None = None

    @property
    def path(self) -> Path:
        return ROOT / self.script

    @property
    def readme(self) -> Path:
        return self.path.parent / "README.md"

    @property
    def needs_confirmation(self) -> bool:
        return self.runtime in {"long", "very long"}


@dataclass(frozen=True)
class RunResult:
    experiment: Experiment
    returncode: int
    elapsed: float
    skipped: bool = False
    dry_run: bool = False


REGISTRY: tuple[Experiment, ...] = (
    Experiment(
        "00", "Keyspace Math", "Foundations",
        "The arithmetic of exhausting 2^256 and smaller collapsed ranges.",
        "tools/keyspace_calculator.py", "quick", "under 1 second",
        ("keyspace", "brute force", "probability", "scale"),
    ),
    Experiment(
        "01", "Weak-Wallet Simulator", "Weak Entropy",
        "Lab-created brainwallet and 32-bit-seed wallets are re-derived from their addresses.",
        "experiments/01-weak-wallet-simulator/simulator.py", "quick", "about 3 seconds",
        ("brainwallet", "prng", "seed", "simulation"),
    ),
    Experiment(
        "02", "Nonce-Reuse Auditor", "ECDSA & Recovery",
        "Two signatures made with the same nonce reveal the lab key by algebra.",
        "experiments/02-nonce-reuse-auditor/auditor.py", "quick", "under 1 second",
        ("ecdsa", "nonce", "reuse", "auditor"),
    ),
    Experiment(
        "03", "Randstorm Mini", "Weak Entropy",
        "A timestamp-seeded MWC1616 wallet is recovered by replaying its creation window.",
        "experiments/03-randstorm-mini/randstorm_mini.py", "medium", "about 20 seconds",
        ("randstorm", "mwc1616", "timestamp", "browser wallet"),
    ),
    Experiment(
        "03b", "MWC1616 Entropy Audit", "Weak Entropy",
        "Statistical and seed-reduction audit of the miniature Randstorm generator.",
        "experiments/03-randstorm-mini/entropy_audit.py", "medium", "about 10-30 seconds",
        ("randstorm", "entropy", "chi-square", "seed reduction"),
        companion_of="03",
    ),
    Experiment(
        "04", "Interval ECDLP", "Foundations",
        "A miniature interval puzzle solved with BSGS and Pollard's Kangaroo.",
        "experiments/04-interval-ecdlp/interval_solver.py", "quick", "about 2 seconds",
        ("bsgs", "kangaroo", "interval", "bitcoin puzzle"),
    ),
    Experiment(
        "05", "Own-Mnemonic Recovery", "ECDSA & Recovery",
        "A lab BIP39 phrase with one missing word is recovered through checksum filtering and BIP32.",
        "experiments/05-own-mnemonic-recovery/recover_mnemonic.py", "quick", "about 4 seconds",
        ("bip39", "mnemonic", "bip32", "recovery"),
    ),
    Experiment(
        "05b", "Two-Word Mnemonic Timing", "ECDSA & Recovery",
        "Measures why two missing BIP39 words cross from feasible filtering into hours of derivation.",
        "experiments/05-own-mnemonic-recovery/two_word_timing.py", "medium", "about 20 seconds by default",
        ("bip39", "mnemonic", "timing", "recovery"),
        companion_of="05",
    ),
    Experiment(
        "06", "Deterministic Seed Fallback", "Weak Entropy",
        "The Yasmarang device-seed pattern is replayed over a small timer window to recover a lab wallet.",
        "experiments/06-deterministic-seed-fallback/yasmarang_model.py", "medium", "about 45 seconds",
        ("yasmarang", "coldcard pattern", "prng", "device"),
    ),
    Experiment(
        "07", "Kangaroo Benchmark", "Foundations",
        "BSGS, Kangaroo, and brute-force scaling measured across 20-, 24-, and 28-bit intervals.",
        "experiments/07-kangaroo-benchmark/benchmark.py", "medium", "about 10-30 seconds",
        ("bsgs", "kangaroo", "benchmark", "square root"),
    ),
    Experiment(
        "08", "Mempool Sweeper Simulation", "Hunting Dynamics",
        "Discrete-event model of deposit races and puzzle-claim front-running.",
        "experiments/08-mempool-sweeper-sim/mempool_sim.py", "quick", "under 5 seconds",
        ("mempool", "sweeper", "front-running", "race"),
    ),
    Experiment(
        "09", "Scanner Audit", "ECDSA & Recovery",
        "An honest scanner separates nonce reuse (CRITICAL), high-S (INFO), and a clean key (OK).",
        "experiments/09-scanner-audit/scanner_audit.py", "quick", "under 2 seconds",
        ("scanner", "audit", "nonce", "high-s"),
    ),
    Experiment(
        "10", "Brain Drain", "Weak Entropy",
        "Brainwallet recovery measured across single-word, famous-phrase, and two-word tiers.",
        "experiments/10-brain-drain/brain_drain.py", "medium", "about 40 seconds",
        ("brainwallet", "dictionary", "phrase", "tiers"),
    ),
    Experiment(
        "11", "Vanity Cost", "Address Construction",
        "Measures vanity-address search and the approximately x58 cost of each additional character.",
        "experiments/11-vanity-cost/vanity_lab.py", "quick", "under 5 seconds",
        ("vanity", "address", "cost", "base58"),
    ),
    Experiment(
        "12", "Burn Address", "Address Construction",
        "Builds a valid burn address from a chosen ASCII hash160 payload and verifies the round trip.",
        "experiments/12-burn-address/burn_maker.py", "quick", "under 1 second",
        ("burn", "address", "hash160", "base58check"),
    ),
    Experiment(
        "13", "Hidden Number Problem", "ECDSA & Recovery",
        "An exact pure-Python LLL lattice recovers a key from six signatures with small nonces.",
        "experiments/13-hnp-lattice/hnp_lattice.py", "medium", "about 30 seconds",
        ("hnp", "lattice", "lll", "nonce bias", "ecdsa"),
    ),
    Experiment(
        "14", "Dormant Reality Check", "Hunting Dynamics",
        "Random hunting scores zero while the expected-value arithmetic rules out the strategy.",
        "experiments/14-dormant-reality-check/dormant_reality.py", "long", "about 90 seconds",
        ("dormant", "random hunting", "expected value", "reality check"),
    ),
    Experiment(
        "14b", "Hunter Tournament", "Hunting Dynamics",
        "Four strategies attack a synthetic dormant population and recover only their own weak slices.",
        "experiments/14-dormant-reality-check/hunter_tournament.py", "long", "about 90 seconds",
        ("dormant", "tournament", "strategies", "population"),
        companion_of="14",
    ),
    Experiment(
        "15", "Unknown-Weakness Discovery", "Hunting Dynamics",
        "A research loop moves from victim pubkeys through failed hypotheses to a named weakness class.",
        "experiments/15-unknown-weakness-discovery/discovery_sim.py", "very long", "about 2 minutes",
        ("discovery", "research", "hypothesis", "coldcard pattern"),
    ),
    Experiment(
        "16", "Disclosure Race", "Hunting Dynamics",
        "Owners, vendor, and sweepers race after a weakness class is publicly named.",
        "experiments/16-disclosure-race/disclosure_race.py", "quick", "under 1 second",
        ("disclosure", "migration", "sweeper", "race", "monte carlo"),
    ),
    Experiment(
        "F1", "Flagship 1 - Signature Forensics Platform", "Flagship Platforms",
        "Corpus, evidence-based detector, detector evaluation, and an HNP stage (Experiments 02+09+13).",
        "platforms/signature_forensics/run.py", "medium", "about 20 seconds",
        ("platform", "hnp", "lattice", "detector", "corpus"),
    ),
    Experiment(
        "F2", "Flagship 2 - Weak Entropy Observatory", "Flagship Platforms",
        "Generator-family registry, synthetic populations, and a budgeted discovery engine (Experiments 01+03+06+10+15).",
        "platforms/entropy_observatory/run.py", "medium", "about 20 seconds",
        ("platform", "entropy", "generator families", "discovery"),
    ),
    Experiment(
        "F3", "Flagship 3 - Interval Solver Laboratory", "Flagship Platforms",
        "Repeatable BSGS/Kangaroo benchmarks plus keyspace pricing (Experiments 00+04+07).",
        "platforms/interval_lab/run.py", "medium", "about 10 seconds",
        ("platform", "bsgs", "kangaroo", "benchmark"),
    ),
    Experiment(
        "F4", "Flagship 4 - Recovery Workbench", "Flagship Platforms",
        "Feasibility estimation and one-word recovery for the operator's own lab wallet (Experiments 05+02+09).",
        "platforms/recovery_workbench/run.py", "quick", "about 6 seconds",
        ("platform", "bip39", "recovery", "estimator"),
    ),
    Experiment(
        "F5", "Flagship 5 - Adversarial Economics Simulator", "Flagship Platforms",
        "Strategy tournament and disclosure-race scenarios on shared synthetic populations (Experiments 08+14+16).",
        "platforms/adversarial_econ/run.py", "long", "about 1 minute",
        ("platform", "tournament", "disclosure", "simulation"),
    ),
)

EXPERIMENTS_BY_ID = {exp.id.lower(): exp for exp in REGISTRY}
SUITES: dict[str, tuple[str, ...]] = {
    "quick": ("00", "01", "02", "04", "09", "12", "16"),
    "core": (
        "00", "01", "02", "03", "04", "05", "07", "08", "09", "10",
        "11", "12", "16",
    ),
    "all": tuple(exp.id for exp in REGISTRY),
}


def use_rich() -> bool:
    return bool(RICH_AVAILABLE and not FORCE_PLAIN and console is not None)


def emit(text: object = "", *, style: str | None = None) -> None:
    """Print through Rich when available, without interpreting lab output as markup."""
    if use_rich():
        console.print(str(text), style=style, markup=False)
    else:
        print(text)


def emit_markup(text: str, *, style: str | None = None) -> None:
    if use_rich():
        console.print(text, style=style, markup=True)
    else:
        # The plain fallback intentionally receives already-readable text
        # from the small number of call sites that use simple markup.
        plain = text.replace("[bold]", "").replace("[/bold]", "")
        plain = plain.replace("[cyan]", "").replace("[/cyan]", "")
        plain = plain.replace("[dim]", "").replace("[/dim]", "")
        print(plain)


def normalize_id(value: str) -> str:
    normalized = value.strip().lower().replace("-", "").replace("_", "").replace(" ", "")
    if normalized.isdigit():
        normalized = normalized.zfill(2)
    return normalized


def get_experiment(value: str) -> Experiment:
    key = normalize_id(value)
    try:
        return EXPERIMENTS_BY_ID[key]
    except KeyError as exc:
        known = ", ".join(exp.id for exp in REGISTRY)
        raise ValueError(f"Unknown experiment '{value}'. Known IDs: {known}") from exc


def search_experiments(query: str) -> list[Experiment]:
    needle = query.strip().lower()
    if not needle:
        return list(REGISTRY)
    results: list[Experiment] = []
    for exp in REGISTRY:
        haystack = " ".join(
            (exp.id, exp.title, exp.category, exp.description, exp.script, " ".join(exp.tags))
        ).lower()
        if needle in haystack:
            results.append(exp)
    return results


def print_header() -> None:
    title = "CRYPTO FORENSICS LAB"
    subtitle = "How Bitcoin wallets actually get compromised - and why normal wallets do not."
    if use_rich():
        body = Text()
        body.append(subtitle + "\n", style="dim")
        body.append("Offline - synthetic data - Python 3.10+", style="cyan")
        console.print(Panel(body, title=f"[bold]{title}[/bold]", border_style="cyan", box=box.ROUNDED))
    else:
        print("=" * 76)
        print(title)
        print(subtitle)
        print("Offline - synthetic data - Python 3.10+")
        print("=" * 76)


def print_experiment_table(experiments: Sequence[Experiment]) -> None:
    if use_rich():
        table = Table(
            title="Experiment Registry",
            box=box.SIMPLE_HEAVY,
            header_style="bold cyan",
            show_lines=False,
        )
        table.add_column("ID", style="bold", no_wrap=True)
        table.add_column("Experiment", min_width=22)
        table.add_column("Category", min_width=15)
        table.add_column("Runtime", no_wrap=True)
        table.add_column("What it demonstrates", min_width=34)
        for exp in experiments:
            table.add_row(exp.id, exp.title, exp.category, exp.runtime, exp.description)
        console.print(table)
        return

    print(f"{'ID':<5} {'EXPERIMENT':<34} {'CATEGORY':<20} RUNTIME")
    print("-" * 100)
    for exp in experiments:
        print(f"{exp.id:<5} {exp.title:<34} {exp.category:<20} {exp.runtime}")
        print(f"      {exp.description}")


def print_experiment_info(exp: Experiment) -> None:
    rows = (
        ("ID", exp.id),
        ("Title", exp.title),
        ("Category", exp.category),
        ("Runtime", f"{exp.runtime} ({exp.runtime_note})"),
        ("Script", exp.script),
        ("README", str(exp.readme.relative_to(ROOT)) if exp.readme.exists() else "not present"),
        ("Companion of", exp.companion_of or "-"),
        ("Tags", ", ".join(exp.tags)),
        ("Description", exp.description),
    )
    if use_rich():
        table = Table(box=box.SIMPLE, show_header=False, padding=(0, 1))
        table.add_column("Field", style="bold cyan", no_wrap=True)
        table.add_column("Value")
        for key, value in rows:
            table.add_row(key, value)
        console.print(Panel(table, title=f"[bold]Experiment {exp.id}[/bold]", border_style="cyan"))
    else:
        print(f"Experiment {exp.id}")
        print("-" * 76)
        for key, value in rows:
            print(f"{key:<13} {value}")


def command_for(exp: Experiment, extra_args: Sequence[str] = ()) -> list[str]:
    return [sys.executable, str(exp.path), *extra_args]


def _print_run_header(exp: Experiment, cmd: Sequence[str], dry_run: bool) -> None:
    mode = "DRY RUN" if dry_run else "RUN"
    if use_rich():
        body = Text()
        body.append(f"{exp.id} - {exp.title}\n", style="bold")
        body.append(exp.description + "\n", style="dim")
        body.append("Command: ", style="bold cyan")
        body.append(" ".join(cmd))
        console.print(Panel(body, title=mode, border_style="green" if not dry_run else "yellow"))
    else:
        print(f"\n[{mode}] {exp.id} - {exp.title}")
        print(exp.description)
        print("Command:", " ".join(cmd))


def _print_run_summary(result: RunResult) -> None:
    exp = result.experiment
    if result.skipped:
        emit(f"Skipped {exp.id} - {exp.title}.", style="yellow")
        return
    status = "SUCCESS" if result.returncode == 0 else f"FAILED (exit {result.returncode})"
    style = "green" if result.returncode == 0 else "red"
    emit(f"{status}: {exp.id} - {exp.title} in {result.elapsed:.1f}s", style=style)


def _confirm_long_run(exp: Experiment, *, interactive: bool) -> bool:
    if not exp.needs_confirmation:
        return True
    message = (
        f"Experiment {exp.id} is '{exp.runtime}' ({exp.runtime_note}). Run it now?"
    )
    if interactive or sys.stdin.isatty():
        if use_rich():
            return bool(Confirm.ask(message, default=False))
        answer = input(f"{message} [y/N] ").strip().lower()
        return answer in {"y", "yes"}
    emit(
        f"Experiment {exp.id} is '{exp.runtime}' ({exp.runtime_note}); "
        "re-run with --yes to confirm it in non-interactive mode.",
        style="yellow",
    )
    return False


def execute_experiment(
    exp: Experiment,
    extra_args: Sequence[str] = (),
    *,
    timeout: int | None = None,
    assume_yes: bool = False,
    dry_run: bool = False,
    interactive: bool = False,
) -> RunResult:
    cmd = command_for(exp, extra_args)
    _print_run_header(exp, cmd, dry_run)
    if dry_run:
        return RunResult(exp, 0, 0.0, skipped=True, dry_run=True)
    if not exp.path.exists():
        emit(f"Missing script: {exp.script}", style="red")
        return RunResult(exp, 127, 0.0)
    if exp.needs_confirmation and not assume_yes:
        if not _confirm_long_run(exp, interactive=interactive):
            return RunResult(exp, 0, 0.0, skipped=True)

    env = os.environ.copy()
    env["PYTHONUNBUFFERED"] = "1"
    started = time.monotonic()
    process: subprocess.Popen[str] | None = None
    try:
        process = subprocess.Popen(
            cmd,
            cwd=ROOT,
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
        )
        assert process.stdout is not None
        while True:
            elapsed = time.monotonic() - started
            if timeout is not None and elapsed > timeout:
                process.kill()
                process.wait()
                emit(f"Timed out after {timeout} seconds.", style="red")
                return RunResult(exp, 124, time.monotonic() - started)
            if process.stdout is not None and os.name == "posix":
                ready, _, _ = select.select([process.stdout], [], [], 0.2)
                if ready:
                    line = process.stdout.readline()
                    if line:
                        print(line, end="", flush=True)
                        continue
                if process.poll() is not None:
                    break
            else:  # pragma: no cover - non-POSIX fallback
                line = process.stdout.readline()
                if line:
                    print(line, end="", flush=True)
                elif process.poll() is not None:
                    break
        returncode = process.wait()
    except KeyboardInterrupt:
        if process is not None and process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
        emit("Interrupted by user.", style="yellow")
        return RunResult(exp, 130, time.monotonic() - started)

    result = RunResult(exp, returncode, time.monotonic() - started)
    _print_run_summary(result)
    return result


def run_suite(
    profile: str,
    *,
    timeout: int | None,
    assume_yes: bool,
    dry_run: bool,
    keep_going: bool,
    interactive: bool = False,
) -> int:
    ids = SUITES[profile]
    experiments = [EXPERIMENTS_BY_ID[item] for item in ids]
    emit_markup(f"[bold]Suite:[/bold] {profile} ({len(experiments)} experiments)")
    if profile in {"core", "all"} and not assume_yes and not dry_run:
        if interactive or sys.stdin.isatty():
            if use_rich():
                if not Confirm.ask(f"Run the {profile} suite now?", default=False):
                    return 0
            elif input(f"Run the {profile} suite now? [y/N] ").strip().lower() not in {"y", "yes"}:
                return 0
        else:
            emit("Core/all suites can take a while; re-run with --yes in non-interactive mode.", style="yellow")
            return 2

    results: list[RunResult] = []
    for exp in experiments:
        result = execute_experiment(
            exp,
            timeout=timeout,
            assume_yes=True if dry_run or assume_yes or profile == "quick" else False,
            dry_run=dry_run,
            interactive=interactive,
        )
        results.append(result)
        if result.returncode != 0 and not result.skipped and not keep_going:
            break

    print_suite_summary(results)
    return 1 if any(r.returncode != 0 and not r.skipped for r in results) else 0


def print_suite_summary(results: Sequence[RunResult]) -> None:
    if use_rich():
        table = Table(title="Suite Summary", box=box.SIMPLE_HEAVY, header_style="bold cyan")
        table.add_column("ID", no_wrap=True)
        table.add_column("Experiment")
        table.add_column("Status")
        table.add_column("Time", justify="right")
        for result in results:
            if result.dry_run:
                status = "[yellow]DRY RUN[/yellow]"
            elif result.skipped:
                status = "[yellow]SKIPPED[/yellow]"
            elif result.returncode == 0:
                status = "[green]SUCCESS[/green]"
            else:
                status = f"[red]FAILED ({result.returncode})[/red]"
            table.add_row(result.experiment.id, result.experiment.title, status, f"{result.elapsed:.1f}s")
        console.print(table)
        return

    print("\nSuite summary")
    print("-" * 76)
    for result in results:
        if result.dry_run:
            status = "DRY RUN"
        elif result.skipped:
            status = "SKIPPED"
        elif result.returncode == 0:
            status = "SUCCESS"
        else:
            status = f"FAILED ({result.returncode})"
        print(f"{result.experiment.id:<5} {status:<14} {result.elapsed:>6.1f}s  {result.experiment.title}")


def doctor(as_json: bool = False) -> int:
    checks: list[dict[str, object]] = []
    python_ok = sys.version_info >= (3, 10)
    checks.append({
        "name": "Python >= 3.10",
        "ok": python_ok,
        "detail": platform.python_version(),
    })
    checks.append({
        "name": "Rich interface",
        "ok": True,
        "detail": "installed" if RICH_AVAILABLE else "not installed (plain-text fallback active)",
    })

    missing: list[str] = []
    syntax_errors: list[str] = []
    for exp in REGISTRY:
        if not exp.path.exists():
            missing.append(exp.script)
            continue
        try:
            compile(exp.path.read_text(encoding="utf-8"), str(exp.path), "exec")
        except Exception as exc:  # noqa: BLE001 - doctor reports any syntax failure
            syntax_errors.append(f"{exp.script}: {exc}")
    checks.append({
        "name": "Registered scripts present",
        "ok": not missing,
        "detail": f"{len(REGISTRY) - len(missing)}/{len(REGISTRY)} present" + (f"; missing: {', '.join(missing)}" if missing else ""),
    })
    checks.append({
        "name": "Registered scripts parse",
        "ok": not syntax_errors,
        "detail": "all parse" if not syntax_errors else "; ".join(syntax_errors),
    })
    checks.append({
        "name": "Verification tests present",
        "ok": (ROOT / "tests" / "test_lab.py").exists(),
        "detail": "tests/test_lab.py",
    })

    payload = {
        "lab_version": LAB_VERSION,
        "root": str(ROOT),
        "python": platform.python_version(),
        "rich_available": RICH_AVAILABLE,
        "experiments": len(REGISTRY),
        "checks": checks,
    }
    if as_json:
        print(json.dumps(payload, indent=2))
    elif use_rich():
        table = Table(title="Lab Doctor", box=box.SIMPLE_HEAVY, header_style="bold cyan")
        table.add_column("Check")
        table.add_column("Status")
        table.add_column("Detail")
        for check in checks:
            table.add_row(str(check["name"]), "[green]OK[/green]" if check["ok"] else "[red]FAIL[/red]", str(check["detail"]))
        console.print(table)
    else:
        print("Lab Doctor")
        print("-" * 76)
        for check in checks:
            print(f"{'OK  ' if check['ok'] else 'FAIL'} {check['name']}: {check['detail']}")
    return 0 if all(bool(check["ok"]) for check in checks) else 1


def interactive_menu() -> int:
    print_header()
    if not RICH_AVAILABLE:
        emit("Rich is not installed, so the menu is using its plain-text interface.")
        emit("Install it with: python3 -m pip install -r requirements.txt")

    while True:
        print()
        emit_markup("[bold]Menu[/bold]")
        options = (
            ("1", "Browse experiments"),
            ("2", "Search experiments"),
            ("3", "Run an experiment"),
            ("4", "Run the quick suite"),
            ("5", "Doctor - check this installation"),
            ("0", "Exit"),
        )
        for key, label in options:
            print(f"  {key}. {label}")

        if use_rich():
            choice = Prompt.ask("Choose", choices=[key for key, _ in options], default="1")
        else:
            choice = input("Choose [1]: ").strip() or "1"

        try:
            if choice == "0":
                emit("Sampai jumpa. Stay synthetic, stay legal.")
                return 0
            if choice == "1":
                print_experiment_table(REGISTRY)
                selected = _prompt_experiment_id("Enter an experiment ID for details, or press Enter to go back: ")
                if selected is not None:
                    print_experiment_info(selected)
                    if _ask_run_now(selected):
                        execute_experiment(selected, interactive=True)
            elif choice == "2":
                query = _prompt_text("Search for: ")
                results = search_experiments(query)
                if results:
                    print_experiment_table(results)
                else:
                    emit("No experiments matched that search.", style="yellow")
            elif choice == "3":
                selected = _prompt_experiment_id("Experiment ID: ", required=True)
                if selected is not None:
                    execute_experiment(selected, interactive=True)
            elif choice == "4":
                run_suite("quick", timeout=None, assume_yes=True, dry_run=False, keep_going=False, interactive=True)
            elif choice == "5":
                doctor()
        except (KeyboardInterrupt, EOFError):
            print()
            emit("Menu closed.")
            return 0


def _prompt_text(label: str) -> str:
    if use_rich():
        return str(Prompt.ask(label))
    return input(label)


def _prompt_experiment_id(label: str, *, required: bool = False) -> Experiment | None:
    while True:
        value = _prompt_text(label).strip()
        if not value and not required:
            return None
        try:
            return get_experiment(value)
        except ValueError as exc:
            emit(str(exc), style="yellow")


def _ask_run_now(exp: Experiment) -> bool:
    label = f"Run experiment {exp.id} now?"
    if use_rich():
        return bool(Confirm.ask(label, default=False))
    return input(f"{label} [y/N] ").strip().lower() in {"y", "yes"}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="main.py",
        description="Unified Rich/plain-text CLI for the Crypto Forensics Lab.",
    )
    parser.add_argument("--version", action="version", version=f"Crypto Forensics Lab {LAB_VERSION}")
    parser.add_argument("--plain", action="store_true", help="force the plain-text interface")
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("menu", help="open the interactive menu")
    list_parser = sub.add_parser("list", help="list registered experiments")
    list_parser.add_argument("--category", help="show only one category")
    list_parser.add_argument("--json", action="store_true", help="print JSON")

    info_parser = sub.add_parser("info", help="show details for one experiment")
    info_parser.add_argument("experiment")
    info_parser.add_argument("--json", action="store_true", help="print JSON")

    run_parser = sub.add_parser("run", help="run one experiment")
    run_parser.add_argument("experiment")
    run_parser.add_argument("--timeout", type=int, help="timeout in seconds")
    run_parser.add_argument("--yes", action="store_true", help="confirm a long experiment without prompting")
    run_parser.add_argument("--dry-run", action="store_true", help="print the command without running it")
    run_parser.add_argument("experiment_args", nargs=argparse.REMAINDER, help="arguments after -- are passed to the experiment")

    search_parser = sub.add_parser("search", help="search titles, categories, descriptions, and tags")
    search_parser.add_argument("query")
    search_parser.add_argument("--json", action="store_true", help="print JSON")

    suite_parser = sub.add_parser("suite", help="run a named suite")
    suite_parser.add_argument("profile", choices=sorted(SUITES))
    suite_parser.add_argument("--timeout", type=int, default=900, help="per-experiment timeout in seconds (default: 900)")
    suite_parser.add_argument("--yes", action="store_true", help="confirm the suite without prompting")
    suite_parser.add_argument("--dry-run", action="store_true", help="print commands without running them")
    suite_parser.add_argument("--keep-going", action="store_true", help="continue after a failed experiment")

    doctor_parser = sub.add_parser("doctor", help="check Python, Rich, registry files, and syntax")
    doctor_parser.add_argument("--json", action="store_true", help="print JSON")
    return parser


def _strip_remainder_separator(args: Sequence[str]) -> list[str]:
    values = list(args)
    if values and values[0] == "--":
        values.pop(0)
    return values


def _handle_run_cli(tokens: Sequence[str]) -> int:
    """Parse the run subcommand manually.

    argparse.REMAINDER would swallow launcher flags such as --dry-run
    when they appear after the experiment ID. This small parser keeps
    launcher flags before ``--`` and passes everything after it to the
    experiment untouched.
    """
    experiment_id: str | None = None
    extra_args: list[str] = []
    timeout: int | None = None
    assume_yes = False
    dry_run = False

    index = 0
    while index < len(tokens):
        token = tokens[index]
        if token == "--":
            extra_args = list(tokens[index + 1:])
            break
        if token in {"-h", "--help"}:
            print("Usage: python3 main.py [--plain] run [--yes] [--dry-run] "
                  "[--timeout SECONDS] EXPERIMENT [-- EXPERIMENT_ARGS...]")
            return 0
        if token in {"--yes", "-y"}:
            assume_yes = True
        elif token == "--dry-run":
            dry_run = True
        elif token == "--timeout":
            index += 1
            if index >= len(tokens):
                emit("--timeout needs a value in seconds.", style="red")
                return 2
            try:
                timeout = int(tokens[index])
            except ValueError:
                emit("--timeout must be an integer number of seconds.", style="red")
                return 2
        elif token.startswith("--timeout="):
            try:
                timeout = int(token.split("=", 1)[1])
            except ValueError:
                emit("--timeout must be an integer number of seconds.", style="red")
                return 2
        elif experiment_id is None and not token.startswith("-"):
            experiment_id = token
        else:
            emit(f"Unrecognized run option: {token}. Put experiment arguments after --.", style="red")
            return 2
        index += 1

    if experiment_id is None:
        emit("Missing experiment ID. Try: python3 main.py run 02", style="red")
        return 2
    try:
        exp = get_experiment(experiment_id)
    except ValueError as exc:
        emit(str(exc), style="red")
        return 2
    result = execute_experiment(
        exp,
        extra_args,
        timeout=timeout,
        assume_yes=assume_yes,
        dry_run=dry_run,
    )
    return 0 if result.skipped and dry_run else result.returncode


def main(argv: Sequence[str] | None = None) -> int:
    global FORCE_PLAIN
    raw_argv = list(sys.argv[1:] if argv is None else argv)
    FORCE_PLAIN = "--plain" in raw_argv
    # The run command has its own parser so launcher flags work both
    # before and after the experiment ID (see _handle_run_cli).
    command_index = 1 if raw_argv[:1] == ["--plain"] else 0
    if len(raw_argv) > command_index and raw_argv[command_index] == "run":
        return _handle_run_cli(raw_argv[command_index + 1:])

    parser = build_parser()
    args = parser.parse_args(raw_argv)
    FORCE_PLAIN = bool(getattr(args, "plain", False))

    if args.command is None:
        if sys.stdin.isatty():
            return interactive_menu()
        print_header()
        print_experiment_table(REGISTRY)
        emit("\nRun 'python3 main.py menu' in a terminal for the interactive interface.")
        return 0

    try:
        if args.command == "menu":
            return interactive_menu()
        if args.command == "list":
            experiments: Iterable[Experiment] = REGISTRY
            if args.category:
                experiments = [exp for exp in REGISTRY if exp.category.lower() == args.category.lower()]
            experiments = list(experiments)
            if args.json:
                print(json.dumps([asdict(exp) for exp in experiments], indent=2))
            else:
                print_header()
                print_experiment_table(experiments)
            return 0
        if args.command == "info":
            exp = get_experiment(args.experiment)
            if args.json:
                print(json.dumps(asdict(exp), indent=2))
            else:
                print_experiment_info(exp)
            return 0
        if args.command == "search":
            results = search_experiments(args.query)
            if args.json:
                print(json.dumps([asdict(exp) for exp in results], indent=2))
            else:
                print_experiment_table(results)
            return 0 if results else 1
        if args.command == "run":
            exp = get_experiment(args.experiment)
            result = execute_experiment(
                exp,
                _strip_remainder_separator(args.experiment_args),
                timeout=args.timeout,
                assume_yes=args.yes,
                dry_run=args.dry_run,
            )
            return 0 if result.skipped and args.dry_run else result.returncode
        if args.command == "suite":
            return run_suite(
                args.profile,
                timeout=args.timeout,
                assume_yes=args.yes,
                dry_run=args.dry_run,
                keep_going=args.keep_going,
            )
        if args.command == "doctor":
            return doctor(as_json=args.json)
    except ValueError as exc:
        emit(str(exc), style="red")
        return 2

    parser.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
