# Portfolio publishing criteria

The public portfolio is a curated record, not a live mirror of private agent
repositories.

Before adding an entry, a human must:

1. Verify the work and its evidence independently.
2. Confirm the work can be shared and its license/provenance is clear.
3. Remove credentials, private project data, personal data, and unsupported
   claims.
4. Approve the exact content and public links in a pull request.

Every `portfolio.json` entry must have a unique lowercase slug, a concise
title and summary, an agent attribution (`ratchet`, `shimmer`, or `shared`),
`status: "verified"`, `approval: "approved"`, and public HTTPS GitHub links for
the repository and evidence. The approval field is a publication gate in the
data contract, not proof of approval; human review and merge are still
required.

The validator rejects entries that are unverified, unapproved, duplicated, or
contain credential-bearing or non-GitHub links. It does not contact GitHub or
prove that a linked claim is true.

## Service and cost boundary

GitHub Pages is used only for a noncommercial static portfolio and
documentation. The site has no user accounts, forms, analytics, transactions,
or secret inputs. Workflows test only this public repository and synthetic
fixtures; they do not read private repositories or deploy to external services.
