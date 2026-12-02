#!/usr/bin/env python3
"""Validate the skill suite and compare stable CLI or file behavior."""

import argparse
from hashlib import sha256
import json
import math
from pathlib import Path
import re
import subprocess
import sys


def check_suite(args):
    root = args.root.resolve()
    documents = sorted((root / "skills").glob("*/SKILL.md"))
    errors = []
    if len(documents) != 30:
        errors.append(f"Expected 30 skills, found {len(documents)}.")
    names = set()
    for document in documents:
        frontmatter = re.match(r"^---\n(.*?)\n---\n", document.read_text(encoding="utf-8"), re.S)
        if not frontmatter:
            errors.append(f"{document.parent.name} has no frontmatter.")
            continue
        name = re.search(r"^name: ([a-z0-9]+(?:-[a-z0-9]+)*)$", frontmatter[1], re.M)
        description = re.search(r"^description: (.+)$", frontmatter[1], re.M)
        if not name or name[1] != document.parent.name or len(name[1]) > 64:
            errors.append(f"{document.parent.name} has an invalid skill name.")
        else:
            names.add(name[1])
        if not description or not 1 <= len(json.loads(description[1])) <= 1024:
            errors.append(f"{document.parent.name} has an invalid description.")
        for resource in re.findall(r"\]\((references/[^)]+)\)", document.read_text(encoding="utf-8")):
            target = (document.parent / resource).resolve()
            if not target.is_relative_to(document.parent.resolve()) or not target.is_file():
                errors.append(f"{document.parent.name} has an invalid reference at {resource}.")
    if "skid" not in names:
        errors.append("Missing the skid entry skill.")
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print(f"Verified {len(names)} skill names, descriptions, and references.")
    return 0


def command_array(text):
    command = json.loads(text)
    if not isinstance(command, list) or not command or not all(isinstance(part, str) for part in command):
        raise ValueError("A command must be a nonempty JSON array of strings.")
    return command


def load_cases(path):
    cases = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(cases, list) or not cases:
        raise ValueError("Provide at least one CLI case.")
    names = set()
    for case in cases:
        if not isinstance(case, dict) or case.keys() - {"name", "args", "stdin"}:
            raise ValueError("Each case accepts name, args, and stdin.")
        name = case.get("name")
        if not isinstance(name, str) or not name.strip() or name in names:
            raise ValueError("Case names must be nonempty and unique.")
        names.add(name)
        args = case.get("args", [])
        if not isinstance(args, list) or not all(isinstance(arg, str) for arg in args):
            raise ValueError(f"{name} has invalid args. Use an array of strings.")
        if not isinstance(case.get("stdin", ""), str):
            raise ValueError(f"{name} has invalid stdin. Use a string.")
    return cases


def byte_details(data):
    return {"bytes": len(data), "sha256": sha256(data).hexdigest()}


def run_case(command, cwd, case, timeout):
    return subprocess.run(
        [*command, *case.get("args", [])],
        cwd=cwd,
        input=case.get("stdin", "").encode("utf-8"),
        capture_output=True,
        timeout=timeout,
        check=False,
    )


def compare_cli(args):
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        raise ValueError("Timeout must be a finite positive number.")
    source_command = command_array(args.source)
    target_command = command_array(args.target)
    cases = load_cases(args.cases)
    mismatches = 0
    for case in cases:
        source = run_case(source_command, args.source_cwd, case, args.timeout)
        target = run_case(target_command, args.target_cwd, case, args.timeout)
        differences = {}
        if source.returncode != target.returncode:
            differences["exit_code"] = {"source": source.returncode, "target": target.returncode}
        for stream in ("stdout", "stderr"):
            source_bytes = getattr(source, stream)
            target_bytes = getattr(target, stream)
            if source_bytes != target_bytes:
                differences[stream] = {"source": byte_details(source_bytes), "target": byte_details(target_bytes)}
        print(json.dumps({"case": case["name"], "match": not differences, "differences": differences}))
        mismatches += bool(differences)
    return int(mismatches > 0)


def file_details(path):
    digest = sha256()
    size = 0
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
            size += len(chunk)
    return {"bytes": size, "sha256": digest.hexdigest()}


def compare_files(args):
    source = file_details(args.source)
    target = file_details(args.target)
    print(json.dumps({"match": source == target, "source": source, "target": target}))
    return int(source != target)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    subcommands = parser.add_subparsers(required=True)

    check = subcommands.add_parser("check", help="Validate the 30-skill package.")
    check.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    check.set_defaults(run=check_suite)

    files = subcommands.add_parser("compare-files", help="Compare file size and SHA-256.")
    files.add_argument("source", type=Path)
    files.add_argument("target", type=Path)
    files.set_defaults(run=compare_files)

    cli = subcommands.add_parser("compare-cli", help="Compare exit codes and output bytes with shared fixtures.")
    cli.add_argument("--source", required=True, help="Source command as a JSON array.")
    cli.add_argument("--target", required=True, help="Target command as a JSON array.")
    cli.add_argument("--cases", required=True, type=Path)
    cli.add_argument("--source-cwd", type=Path)
    cli.add_argument("--target-cwd", type=Path)
    cli.add_argument("--timeout", default=10, type=float)
    cli.set_defaults(run=compare_cli)

    args = parser.parse_args(argv)
    try:
        return args.run(args)
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        print(error, file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
