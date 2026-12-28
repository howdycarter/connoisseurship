# Install the review skill

Use a project install to try Connoisseurship in one repository. Run these commands from a trusted Connoisseurship checkout with Python 3.10 or newer. Replace `../my-project` with the existing project directory and `codex` with your CLI from the table. The preview lists every file it would write.

```sh
python tools/install_skill.py codex --project ../my-project --dry-run
python tools/install_skill.py codex --project ../my-project
```

For a personal install across projects, use `--user` instead of `--project PATH`. For example, `python tools/install_skill.py claude --user` installs the skill for Claude Code on this machine. Use `python3` if that is how your system runs Python 3.

## Find the skill

Each destination below contains a folder named `removing-ai-slop`. Open the target project in a new CLI session and check which copy it found.

| CLI and official guide | Installer argument | Project folder | Personal folder | Check in the CLI |
| --- | --- | --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `codex` | `.agents/skills` | `~/.agents/skills` | `/skills` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `claude` | `.claude/skills` | `~/.claude/skills` | `/skills` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `gemini` | `.gemini/skills` | `~/.gemini/skills` | `/skills list` |
| [Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) | `copilot` | `.github/skills` | `~/.copilot/skills` | `/skills get removing-ai-slop` |

Gemini CLI and Copilot CLI can also read the Codex location. Copilot CLI can use the project’s Claude Code location too. Check for an existing copy before installing another. [Gemini discovery](https://geminicli.com/docs/cli/skills/) and [GitHub discovery](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) explain the shared paths.

If a project skill is missing, check the CLI’s workspace trust message and confirm the project path. For example, Gemini CLI can skip project skills in an untrusted folder. The installer never changes trust settings.

Try a review without editing any files.

> Use the removing-ai-slop skill to review this sentence for the billing team. “Our team improved invoice processing.” What evidence is missing? Keep the original file untouched.

A useful response asks for a measured change or a remaining limitation. It should avoid inventing either. For a project install with Codex, you can also check the scanner from the target project with `python .agents/skills/removing-ai-slop/tools/slopgate.py --list-rules`.

## What gets copied

The installer works offline with standard-library Python. It copies the [skill instructions](../SKILL.md), chapter guides, reference index, license, Slopgate, grader, configuration example and their documentation. It records the installed file hashes in `.connoisseurship-files.json`. The full checkout keeps the corpus, examples, benchmarks and development tools.

The installer leaves the project’s instructions, configuration and tool permissions alone. Run scans from the target project directory so Slopgate reads its [project profile](PROFILES.md). When scanning a whole project, exclude installed skill folders if you only want to grade your own files.

## Update or remove

Choose the version you want in the source checkout. Preview the update with the same CLI and scope as the original install.

```sh
python tools/install_skill.py codex --project ../my-project --update --dry-run
python tools/install_skill.py codex --project ../my-project --update
```

Repeating an unchanged install is safe. The installer refuses to overwrite an unmanaged skill, a linked destination or an edited file. If it reports a conflict, move the existing `removing-ai-slop` directory outside the discovery folder, install a fresh copy and compare your saved edits. To remove the skill, move just that directory outside the discovery folder and restart the CLI.
