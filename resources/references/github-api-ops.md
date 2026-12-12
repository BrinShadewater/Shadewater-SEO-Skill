<!-- Updated: 2026-12-12 -->
# GitHub API Ops Guide (SEO Automation)

Operational guidance for API-backed repository SEO scripts.

## Authentication

Preferred environment variables:

- `GITHUB_TOKEN`
- `GH_TOKEN`

Fallback behavior:

- If token is missing, run local/static checks only.
- Mark API sections as `Unknown` with explicit environment limitation notes.

## Recommended Token Model

- Fine-grained PAT scoped to target repository.
- Minimum required permissions:
  - Read access to metadata for basic repository details.
  - [Administration read](https://docs.github.com/en/rest/metrics/traffic) for fine-grained tokens accessing repository traffic. Keep metadata edits in a separate, explicitly authorised workflow.

For org-wide automation, use a GitHub App with least-privilege permissions.

## Endpoint Strategy

- Use GraphQL for consolidated repository metadata and topic fetches.
- Use REST for traffic and community profile endpoints.

Typical endpoints:

- `GET /repos/{owner}/{repo}`
- `GET /repos/{owner}/{repo}/community/profile`
- `GET /repos/{owner}/{repo}/traffic/views`
- `GET /repos/{owner}/{repo}/traffic/clones`
- `GET /repos/{owner}/{repo}/traffic/popular/referrers`
- `GET /repos/{owner}/{repo}/traffic/popular/paths`
- `GET /search/repositories?q=...`

## Rate-Limit Handling

- Read and log:
  - `X-RateLimit-Limit`
  - `X-RateLimit-Remaining`
  - `X-RateLimit-Reset`
- When rate limited, respect `Retry-After` and wait until `X-RateLimit-Reset` if no requests remain. Use [GitHub’s bounded retry guidance](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api) for secondary limits. A permission denial needs an access check instead of repeated requests.

## Security Rules

- Never print or persist token values.
- Redact auth headers in debug logs.
- Prefer environment variables over CLI token flags where possible.

## Persistence Rules

- Archive traffic snapshots to local append-only files.
- Include UTC timestamp and repo slug in each record.
- Do not overwrite historical snapshots without explicit operator action.
