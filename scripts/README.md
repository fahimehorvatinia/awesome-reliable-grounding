# Reproduce the survey results

Run from the repository root with Python 3.9 or later and NumPy. The offline check rebuilds tables in a temporary directory, compares them with the released files, verifies archived search counts and checks the paper index. It uses saved predictions and requires no model downloads.

```sh
python3 -B scripts/verify_release.py
```

## Individual commands

Only the paired analysis requires NumPy. The other commands below use the standard library.

| Command | Result |
| --- | --- |
| `python3 -B data/rebuild.py` | Rebuild the [corpus and analysis tables](../data/README.md) from frozen inputs and coding decisions. |
| `python3 -B search/reproduce.py` | Check [search totals](../search/README.md), query membership and screening coverage. |
| `python3 -B diagnostic/summarise.py` | Recompute [paired metrics and intervals](../diagnostic/README.md) from saved predictions. |
| `python3 -B scripts/build_readme.py` | Regenerate the paper index from the data and [catalog](readme_catalog.json). |
| `python3 -B scripts/build_readme.py --check` | Compare the index with the generated version without writing. |
