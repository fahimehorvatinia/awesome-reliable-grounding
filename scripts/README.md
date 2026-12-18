# Reproduce the revised survey records

Run the following from the repository root with Python 3.9 or later. The complete offline check needs NumPy. It reproduces the main tables in a temporary directory, checks the search totals, compares the paired metrics and checks the public index. It does not train or download models.

```sh
python3 -B scripts/verify_release.py
```

## Update specific outputs

| Command | Effect |
| --- | --- |
| `python3 -B data/rebuild.py` | Rebuilds the revised corpus, CSV exports and sensitivity tables from the frozen inputs and coding decisions. |
| `python3 -B search/reproduce.py` | Checks the saved query counts, candidate memberships and screening coverage offline. |
| `python3 -B diagnostic/summarise.py` | Recomputes the paired results and intervals from the saved predictions. Requires NumPy. |
| `python3 -B scripts/build_readme.py` | Rebuilds the public index from the current records and the survey and benchmark catalog. |
| `python3 -B scripts/build_readme.py --check` | Verifies the index without writing to it. |

The other scripts here are historical utilities for the [original release](https://github.com/fahimehorvatinia/awesome-reliable-grounding/tree/2ba9baef0a0e1e3f23e0556ec4ceeab038b63eff). They may expect inputs from earlier stages or use earlier definitions. For the current definitions and analysis, see the [coding notes](../data/README.md), [search records](../search/README.md) and [diagnostic instructions](../diagnostic/README.md).
