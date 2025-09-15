# Contributing

We welcome fixes, clarifications, and new samples. Follow the steps below to get your contribution merged quickly.

## Workflow
1. Fork or clone the repository.
2. Create a feature branch named `topic/<short-description>`.
3. Make focused changes and add or update documentation/tests as needed.
4. Run applicable linters or unit tests within the sample or SDK folder you touched.
5. Submit a pull request summarizing the problem, solution, and validation steps.

## Writing Guidelines
- Prefer plain-language explanations over jargon. Assume the reader is new to DataStream FYI.
- Include prerequisites, configuration steps, and cleanup instructions in every sample README.
- Use fenced code blocks with language hints for commands and snippets.
- Keep ASCII encoding unless the file already contains non-ASCII characters.

## Folder Conventions
- `docs/` – Markdown files only.
- `sdks/` – Language-specific subfolders with source and README.
- `samples/` – Self-contained apps or scripts with clear setup docs.

## Commit Hygiene
- Keep commits scoped to a single logical change.
- Reference related issues (e.g., `Fixes #42`) in the pull request description.
- Do not commit secrets, API keys, or `.env` files.

## Support
Need help or want to propose a bigger addition? Open an issue first to align on scope or contact your FYIsoft solution architect.
