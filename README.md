# design-md-collector

I forked the original collection because I wanted a leaner layout and a few extra utilities.

## Install

```bash
pip install design-md-collector
```

## Usage

Drop a `DESIGN.md` file into your project root and run:

```bash
design-md-collector generate
```

The command reads the file and creates a starter UI scaffold in a `ui/` folder.

## What I changed

- Trimmed the README to focus on practical steps.
- Added a small health‑check script and a CLI helper.
- Updated the package metadata to version 2.0.0.
- Reorganized the source layout into `src/` and `extras/`.

## Acknowledgements

Big thanks to the maintainers of [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) – this project started as a fork of their work and I built on top of it.