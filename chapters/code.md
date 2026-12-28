# Code: removing AI slop

Diffs: comments, defense, types, naming, structure, tests, and PR prose. Prose tells behind PR text live in [writing](writing.md). Interface construction lives in [ui](ui.md).

See also: [writing](writing.md), [ui](ui.md), [ux](ux.md) for error states users meet. Index and the four tests: [../SKILL.md](../SKILL.md).

## Code tells and removal rules

Sources: Stop AI Slop 22-pattern catalog (dev.to); emil-unslop-code skill summary; deslop skill (Claude Skills); deslopper repo.

Framing that recurs: nobody flags AI code for one bad line. The accumulation is the watermark. A comment narrating every statement, a try-catch around code that cannot throw, a fallback to an empty array, a helper that already exists two files over. It compiles and passes tests and still costs: buried intent, hidden failures, doubled surface for the next reader. Models over-defend, over-comment, and over-scaffold because that makes a snippet survive in isolation. Inside a codebase it is slop. Default fix is deletion, not rewriting.

Two tests first:
- Does this need to exist? If a feature, abstraction, flag, or line is not required, delete it. Cleaning code that should not exist is wasted work.
- Portability test: if a function, comment, or sentence could move unchanged into an unrelated project, it carries no information about this one. Generic names and initialize-the-service comments fail this test.

### Comment tells

- Narrated comments restating the next line: increment the counter, loop through each item, return the result.
- Comments talking to the reviewer about the diff: updated to use the new API, removed the old implementation, now handles null, NEW, Fixed.
- Stale or lying comments describing behavior the code no longer has.
- Docstrings and parameter docs on simple functions where the file has none.

Rule: keep a comment only if it states something the code cannot. A constraint, a unit, a tradeoff, the bug it works around. Delete the rest. Match the surrounding file's comment density.

### Defense and error-handling tells

- Try-catch theater around code that cannot throw, or broad except that swallows the error.
- Silent fallbacks: empty array, zero, null, or a default that turns bad input into a quiet wrong answer.
- Defensive bloat: null checks where the value is guaranteed, type guards for internal trusted callers, validation of already-validated data, triple null checks.
- Missing trust-boundary checks in the other direction: no authorization on a new endpoint, validation only on the client. That is slop too, of the under-defended kind.
- Retries ignoring Retry-After, no timeouts, no rate-limit handling, non-idempotent retries, race conditions.

Rule: when removing a catch or fallback forces a choice on bad input, choose the loud failure. A throw or a failed build beats a quiet wrong answer. Keep validation and authorization at trust boundaries, error handling that prevents data loss, and load-bearing domain rules. Judge against the codebase: if no similar code has try-catch, the new one is probably slop. If the codebase handles errors everywhere, do not strip it all at once.

### Type and naming tells

- Casts to any, as unknown as Type chains, ts-ignore, non-null assertions used to bypass type errors instead of fixing them.
- Generic naming: data, result, process, handle, manager, helper, utils, enhanced, V2, legacy alias kept for backwards compatibility nobody asked for.
- Verbose names that repeat the type or the file path.

Rule: fix the type properly. Name things after the domain: invoice lines, not data. Rename before you abstract.

### Structure tells

- Speculative abstraction: one-implementation interfaces, single-product factories, one-call wrappers, config knobs for hypothetical futures.
- Reinvented standard library, and duplicate helpers that already exist elsewhere in the repo.
- God functions and shotgun diffs. Architecture and layer violations.
- Dead code, dead scaffolding, unused imports, commented-out code, debug logs and console.log left in, TODOs with no owner.
- Formatting noise: reformatting unrelated modules, drive-by changes outside the task.
- Import style violations, such as inline imports where the file imports at top.
- Performance slop: N+1 queries, unbounded result sets.
- Hallucinated APIs and packages. The Stop AI Slop catalog cites a USENIX Security 2025 study of 2.23 million AI samples finding 19.7 percent referenced a package that does not exist, with invented names recurring across runs. Verify every new dependency exists and is the right one before it lands.
- Secrets in code or logs.
- Plausible but wrong logic: off-by-one, inverted conditions, wrong boundaries, skipped edge cases. It looks thorough. That is the failure mode.

### Test slop

- Assertions that cannot fail. Tautological tests.
- Tests that mirror the bug they were written from.
- Skipped tests left behind. Failing assertions edited to make the suite green.
- False success reporting: claiming tests passed on a run that errored.

Rule: a test that cannot fail is worse than no test because the suite is now lying. Never edit an assertion to pass without proving the new expected value from the spec. Report test results from the actual run output.

### Commit and PR prose slop

- Past-tense commit subjects where the repo uses imperative, or the reverse. Match the repo.
- Tool footers and generated-by lines.
- Diff checklists restating every file changed.
- Warm-up openers and buzzwords in PR descriptions: seamless, robust, leverage, at scale, deep dive, here's the thing, it's worth noting.
- Setup-then-reveal contrasts, nobody-tells-you hype, colon drama, encore paragraphs that repeat the summary.

Rule: PR text states why, what changed in behavior, and how it was verified. Nothing that could move unchanged into another repo's PR.

### Code removal workflow

1. Scan the diff in order: comments, defense, types, naming, structure, logging, tests, scope.
2. Delete first. Rewrite only where behavior must survive.
3. Match the room: mirror the codebase's comment density, naming, and error-handling idiom. Slop is relative to the file it lands in.
4. Check consistency before removing: does the pattern appear repeatedly in the diff, is it inconsistent with the original file, is it fixing a real bug. Remove only what clearly does not fit local convention.
5. Never add an abstraction, dependency, or config knob in the same pass that removes one.
6. Self-review blindness is real: the agent that wrote the bug is the worst reviewer of it. Get an independent pass, and add an eval or fixture set if the cleanup claim needs to be checkable. A checker that invents problems on clean code is worse than one that misses a few.

## Sources

Code:
- https://dev.to/kirankunapuli/the-22-patterns-of-ai-code-slop-and-how-to-delete-13de
- https://skillagent.dev/skill/jenilutfifauzi/emil-unslop-code
- https://claudeskills.club/skills/deslop-by-sontek
- https://github.com/ivorpad/deslopper


## Chapter checklist

- [ ] Every new abstraction, flag, dependency, and line needs to exist
- [ ] Comments state what code cannot, or they are deleted
- [ ] No swallowed errors or silent fallbacks. Bad input fails loudly
- [ ] Validation and authorization present at trust boundaries
- [ ] No any-casts, ts-ignore, or non-null assertions papering over type errors
- [ ] Names carry domain meaning. No data, process, handle, or manager generics
- [ ] No dead code, debug logs, unused imports, or drive-by reformatting
- [ ] New dependencies verified to exist and to be the right ones
- [ ] Tests can fail. Results reported from the actual run output
- [ ] Diff matches the surrounding codebase in density, naming, and idiom
- [ ] PR text states why, behavior change, and verification. Nothing portable
