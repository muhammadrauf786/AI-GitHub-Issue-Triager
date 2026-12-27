# AI GitHub Issue Triager: Auto Label Sketch, Honest Limits

A small Python sketch that fetches open unlabelled GitHub issues, skips bot authors and bot last commenters, asks a language model to classify each issue as bug, enhancement, question or invalid, flags bug reports without reproduction steps as needs-info with a drafted reply, and applies the label and comment only when an explicit apply flag is passed. Dry run is the default, which is the right design.

Write-up with honest limits: https://muhammadrauf.com/ai-github-issue-triager-auto-label-issues/

## Honest scope

- Credit: dry run by default, apply flag opt in, bot author and bot last commenter skips, labelled issues left alone, JSON mode, temperature 0.2.
- No GitHub token does not stop the run. It returns three invented mock issues, numbers 101 to 103, for any repository name, verified, bot issue included in the fetch result. Fetch failure returns an empty list and the main loop celebrates no unlabelled issues with a success exit, verified. Never trust a run summary from this code yet.
- No model key, provider failure and bad JSON all silently classify every issue as question, verified identical fallback. With the apply flag that guess becomes a real label, and labelled issues are skipped later, so the mistake seals itself.
- The model reply is unvalidated. Verified: an invented category outside the allowed four was accepted as the label, a string false needs-info value was truthy so the label flipped and the reply would post, and a drafted reply containing a link and a maintainer mention was accepted unchecked. A list shaped reply crashes the main loop, verified. Issue title and body are unfenced prompt input from the public internet, so a reporter can try to steer the label and the posted comment.
- Fetch includes pull requests, verified, because the issues endpoint returns them and the code never checks the pull request marker. Every unlabelled item downloads its full comment list, no limits, no rate limit handling. One deleted author account makes the whole fetch return empty, verified. Empty bodies are sent to the model as the word None and a 200,000 character body is sent whole, both verified.
- Apply adds the label before the comment, so a comment failure leaves a public needs-info label with no explanation, verified. Missing raw issue is a silent no-op, verified. Exit code is always success. Token scopes are never checked against the least privilege plan. Needs-info is never removed when the reporter replies, priority-only labelled issues never get a category, wrong bot labels are never revisited.
- The single test asserts the mock behaviour, three issues with a bot among them, and reaches the live API if a real token is present in the environment. README and licence were empty, MIT added.

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-GitHub-Issue-Triager.git
cd AI-GitHub-Issue-Triager
pip install -r requirements.txt
# Create a .env file with GITHUB_TOKEN and OPENAI_API_KEY, then dry-run first:
python -m src.triage_ai owner/repository
# Only when the recommendations look right:
python -m src.triage_ai owner/repository --apply
```

## Testing

All Python files compile on 28 December 2026. Client and classifier were executed directly with stubbed dependencies covering mock issues for any repository, missing key and provider failure question fallback, invented category with string false needs-info and link reply, bad JSON, list reply crash, empty and 200,000 character bodies, pull request inclusion, labelled and bot skips, deleted author and fetch error empty results, partial apply and silent missing raw issue. Existing test suite not run, pytest and runtime libraries are not installed. No live GitHub or model call made.

## Build order

1. Fail closed on missing token or key, fetch errors exit nonzero, mock mode only behind a test flag.
2. Exclude pull requests, cap run size, last comment only, deleted author safe, rate limit backoff.
3. Allowlist categories, real boolean, abstain unlabelled on failure, confidence and rationale recorded.
4. Template the needs-info comment, strip links and mentions, full text shown in dry run.
5. Fence issue text as untrusted data, truncate long bodies, empty body handled explicitly.
6. Needs-info removal on reporter reply, idempotent apply, partial failure reporting, token scope warning, fixture tests.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep dry run default, validation and honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
