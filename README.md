# doten

doten is a Python tool that checks HTML pages for images without alt text and prints a short report you can diff in CI.

Parses HTML and reports img elements with no alt attribute or with placeholder alt text.

## Install

```sh
git clone https://github.com/gomyx/doten
cd doten
```

It needs Python 3.10 or newer and nothing else: the whole tool is `main.py`.

## Usage

```sh
python3 main.py sample.html
```

Pass several files at once, or `-` to read standard input. From your own code:

```python
from main import check

with open("sample.html", encoding="utf-8") as f:
    for line, message in check(f.read()):
        print(line, message)
```

## What it checks

- An `img` element with no `alt` attribute at all.
- An `img` whose alt text is a placeholder such as `image`, `photo` or `picture`.
- An empty `alt=""` is accepted, since it correctly marks a decorative image.

## Options

| Option | Effect |
|---|---|
| `--json` | print one JSON object per finding |
| `--quiet` | print nothing; only set the exit status |
| `--max N` | stop after N findings |

## Example

Running it on the `sample.html` file in this repository prints:

```text
sample.html:4: img chart.png has no alt attribute
sample.html:6: img team.jpg has placeholder alt text 'photo'
```

## Exit status

`0` when nothing is found, `1` when there are findings, `2` when a file cannot be read.

## Use in CI

Run `python3 main.py <files>` as a build step. The job fails when doten finds images without alt text in your HTML pages, and the log shows each file and line. Add `--json` if another tool reads the output.

## Design

- Findings are sorted by line, so two runs over the same input print the same report.
- Findings go to standard output and errors to standard error.
- No network access, no configuration file and no dependencies; flags only.

## FAQ

**Does it change my files?**
No. doten only reads its input and never writes to it.

**Can it check many files at once?**
Yes. Pass them all on the command line; the exit status covers the whole run.

## Background

Screen readers announce the file name when an image has no alt attribute. An empty alt attribute is the correct way to mark an image as decorative. WCAG 2.2 success criterion 1.1.1 requires a text alternative for non-text content. Alt text such as 'image' tells the listener nothing the role did not already say.

## Limitations

It does not judge whether real alt text is accurate.

## License

MIT. See [LICENSE](LICENSE).
