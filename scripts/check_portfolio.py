#!/usr/bin/env python3
"""Validate the public portfolio index without network access."""

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit


SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
REQUIRED_FIELDS = {
    "id",
    "title",
    "summary",
    "agent",
    "status",
    "approval",
    "repository_url",
    "evidence_url",
}
ALLOWED_AGENTS = {"ratchet", "shimmer", "shared"}


class PortfolioError(ValueError):
    """Raised when a portfolio entry violates the public data contract."""


def _validate_github_url(value, label, entry_id):
    if not isinstance(value, str) or not value:
        raise PortfolioError(f"{entry_id}: {label} must be a URL")
    try:
        parsed = urlsplit(value)
        hostname = parsed.hostname
        port = parsed.port
    except ValueError as error:
        raise PortfolioError(f"{entry_id}: invalid {label}") from error

    if (
        parsed.scheme != "https"
        or hostname != "github.com"
        or port is not None
        or parsed.username is not None
        or parsed.password is not None
        or not parsed.path.strip("/")
        or any(character.isspace() for character in hostname)
    ):
        raise PortfolioError(
            f"{entry_id}: {label} must be a public HTTPS GitHub URL "
            "without credentials"
        )


def validate_portfolio(entries):
    if not isinstance(entries, list):
        raise PortfolioError("portfolio must be a JSON array")

    seen = set()
    for index, entry in enumerate(entries, start=1):
        if not isinstance(entry, dict):
            raise PortfolioError(f"entry {index}: must be a JSON object")

        missing = REQUIRED_FIELDS - entry.keys()
        extra = entry.keys() - REQUIRED_FIELDS
        if missing:
            raise PortfolioError(
                f"entry {index}: missing fields: {', '.join(sorted(missing))}"
            )
        if extra:
            raise PortfolioError(
                f"entry {index}: unexpected fields: {', '.join(sorted(extra))}"
            )

        entry_id = entry["id"]
        if not isinstance(entry_id, str) or not SLUG.fullmatch(entry_id):
            raise PortfolioError(f"entry {index}: id must be a lowercase slug")
        if entry_id in seen:
            raise PortfolioError(f"duplicate portfolio id: {entry_id}")
        seen.add(entry_id)

        for field in ("title", "summary"):
            value = entry[field]
            if (
                not isinstance(value, str)
                or not value.strip()
                or "\n" in value
                or "\r" in value
            ):
                raise PortfolioError(
                    f"{entry_id}: {field} must be one non-empty line"
                )

        agent = entry["agent"]
        if not isinstance(agent, str) or agent not in ALLOWED_AGENTS:
            raise PortfolioError(
                f"{entry_id}: agent must be one of "
                f"{', '.join(sorted(ALLOWED_AGENTS))}"
            )
        if entry["status"] != "verified":
            raise PortfolioError(f"{entry_id}: status must be verified")
        if entry["approval"] != "approved":
            raise PortfolioError(f"{entry_id}: approval must be approved")

        _validate_github_url(entry["repository_url"], "repository_url", entry_id)
        _validate_github_url(entry["evidence_url"], "evidence_url", entry_id)
    return entries


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("portfolio", type=Path, help="path to portfolio JSON")
    args = parser.parse_args(argv)

    try:
        with args.portfolio.open(encoding="utf-8") as file:
            entries = json.load(file)
        validate_portfolio(entries)
    except (OSError, json.JSONDecodeError, PortfolioError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2

    print(f"Validated {len(entries)} portfolio entries.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
