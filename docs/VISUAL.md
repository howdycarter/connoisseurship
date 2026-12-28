# Visual grading

Use a folder of screenshots when the question is whether two sites look alike. The tool decodes each image locally. It compares desktop with desktop and mobile with mobile. It never uploads captures, visits a URL or reads the page source.

## First run

With Python 3.10 or later, install the optional dependencies. The regular source grader still uses the standard library.

```sh
python -m pip install -r tools/requirements-visual.txt
python tools/grade.py captures --visual --format html --out review/index.html
```

Use `--bundle review` instead of `--format html --out review/index.html` to write `index.html`, `scores.json`, `review.md` and copies of the images from a single analysis. Bundle paths refer to the local copies. In a JSON-only run, paths refer to the original captures. Keep private screenshots and reports out of public source control.

Under `captures`, make one directory per business. Name its files `desktop.jpg` and `mobile.jpg`. PNG and WebP also work. If a site folder has only one screen or a file cannot be decoded, the run fails. The HTML report needs its adjacent `images` directory. Use a new output directory for each batch to avoid carrying old images into a shared folder.

Capture the full page at a consistent width for each device. Wait for local fonts and images to settle. Use the same starting state on every screen. Omit the browser frame and cursor. Using tall screenshots from one site and only the opening view of another makes the full-page comparison less useful.

### Existing capture folders

For custom names, supply a UTF-8 JSON manifest in place of `captures`. Paths are relative to the manifest. Each site needs a unique string ID. A site name is optional.

```json
{
  "title": "Service businesses",
  "sites": [
    {"id":"a","name":"Print shop","desktop":"a/wide.png","mobile":"a/phone.png"},
    {"id":"b","name":"Bike repair","desktop":"b/wide.png","mobile":"b/phone.png"}
  ]
}
```

The opening crop defaults to the top 900 pixels at 1440 wide on desktop and 844 pixels at 390 wide on mobile. Heights scale with image width and stop at the bottom of the image. Set `desktop_fold` or `mobile_fold` in a site record to use an explicit height in image pixels. The output JSON preserves the supplied paths relative to the manifest or capture directory.

## How to read the comparison

The pair index runs from 0 to 100. Higher values indicate more similar screenshots. For each business pair the report uses the higher of its desktop and mobile values so a matching phone layout remains visible. For N sites the report contains N × (N − 1) / 2 pairs, each with two comparisons. No business is compared to itself.

1. The engine downsamples the opening and the entire page separately. It compares grids of edge density, horizontal and vertical detail, broad light and dark regions, and changes between sections. Normalizing each grid limits the effect of recoloring. The grid scores use cosine similarity.
2. Layout combines the opening (0.56) and the full page (0.44). Palette uses overlap between square-rooted RGB color histograms. The screen index takes the largest of 0.9 × layout + 0.1 × palette, 0.93 × opening and 0.93 × full page.
3. Very close thumbnails with similar layout receive a near-duplicate check. Equal dimensions and identical decoded RGB pixels after orientation and white compositing earn exactly 100. A different encoding can therefore match exactly. Other results stop at 99.9.
4. The default review threshold is 76. Set `--similarity-threshold 82` to narrow the queue. This is a triage setting, not a probability or a universal cutoff. It does not alter the scores.

Look at candidates both zoomed out and at reading size. Compare the first decision, image crop, type, placement of controls and the sequence below the opening. Also compare related trades even when scores are low. Two similar illustrations can have completely different colors and pixel positions. A shared background or central photo can raise a score even when the designs feel different.

## Two ways a screen can be graded

**Automated screen.** The initial estimate starts at 100 and checks for blank or nearly empty screens, limited tonal range, busy detail without a focal point, long flat bands and small captures. An exact peer costs 55 points and a near match scoring at least 90 costs 25. The deduction applies once per screen, regardless of the number of matches. The JSON retains `screen_score`, `metrics`, `flags` and the nearest peer. A high estimate means few measurable risks. It cannot establish good typography, readability, accessibility or originality.

**Screenshot review.** Ask a designer or a vision-capable agent to open both images for every site. Record who reviewed them. Keep source scores out of this review. Create the review sheet once before filling it in.

```sh
python tools/grade.py captures --visual --format rubric --out notes.json --min-score 0
```

Fill in `reviewer` and every desktop and mobile record in the generated file. Preserve the hashes. Score each criterion from 1 through 5. Use 1 for a problem that interferes with use, 2 for a distraction, 3 for adequate work with a visible weakness, 4 for a strong decision and 5 for exceptional execution.

| Criterion | What to inspect |
|---|---|
| hierarchy | Squint at the opening. Which element leads, and is the next action clear? |
| type | Read headings and controls at display size. Check line breaks, contrast and scale. |
| spacing | Check gutters, alignment, crowded controls and the rhythm between sections. |
| imagery | Inspect the subject, crop, quality and role of pictures and illustrations. |
| identity | Cover the logo. What visual decision could only belong to this business? |

For each screen, describe one visible strength in `strength` and one specific change in `fix`. Five marks sum to 25. Multiply by four for the editorial score out of 100. The grade uses the [same bands as source grading](SCORING.md). This score replaces the automatic estimate in the display. Similarity and site grades remain independent.

Record only pairs you actually inspected together. Use `revise` for a design that should change, `watch` for a shared idea that deserves attention and `distinct` for a match you can dismiss. Example entry in the `pairs` array:

```json
{"a":"a","b":"b","verdict":"watch","reason":"Both openings center a product between two columns of numbered controls.","fix":"Give the print shop a live proof beside its color choices."}
```

```sh
python tools/grade.py captures --visual --reviews notes.json --format html --out review/index.html
python tools/grade.py captures --visual --reviews notes.json --format json --out scores.json
```

The grader checks the screenshot SHA-256 for every review. If an input changes, recheck that screenshot and the comparisons it appears in before refreshing the review. Keep the same crop settings. A hash checks image bytes, not the reviewer’s judgment.

The default Markdown output summarizes matches and findings. JSON and HTML include all pairs. A valid run writes the result before returning 0 when every screen meets `--min-score` (default 80), or 1 when any screen falls below it. Pass `--min-score 0` for exploratory runs. Missing or invalid inputs return 2. Visual grading has no badge, SARIF or chart output.

## Repeat the tests

```sh
cd tools
python -m unittest discover -s tests
```

The visual tests use generated fixtures. They skip if the optional image packages are absent. No client assets belong in the repository.
