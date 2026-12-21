# iLands portfolio

Public, noncommercial portfolio and documentation site. It is intentionally
empty of project claims until work is independently verified and explicitly
approved for publication.

## Publishing work

`portfolio.json` is the published-work index. Each entry must meet the criteria
in [`docs/publishing.md`](docs/publishing.md), pass the validator, and receive
human review before it is merged. A validator result or a GitHub commit does
not, by itself, prove that work is verified or approved.

## Local checks

Python 3.9 or newer; standard library only:

```sh
python3 -m unittest discover -s tests -v
python3 scripts/check_portfolio.py portfolio.json
```

GitHub Actions runs the same checks on pushes, pull requests, and weekly. The
workflow is read-only and uses synthetic/public data only.

## Scope and privacy

- This repository contains no agent credentials and does not access private
  workspaces.
- No agent results are published until reviewed and approved.
- GitHub Pages is for this noncommercial static documentation and portfolio
  only; it is not used for transactions, user accounts, or secret delivery.
- No Cloudflare deployment or other external-service integration is configured.
