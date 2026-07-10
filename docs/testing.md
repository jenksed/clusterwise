# Testing

Clusterwise uses the Python standard library.

```bash
make setup
make validate
make build
make test
python3 scripts/link_check.py site
python3 scripts/check_generated.py
```

`make validate` checks source contracts and relationships. `make build` atomically regenerates `site/`. Unit tests include valid output plus negative mutations for duplicate IDs, references, cycles, vocabulary reinforcement, unsafe commands, cleanup, diagram descriptions, placeholders, immutable KTH revisions, links, offline assets, semantic output, and reproducible archives.

`check_generated.py` builds to a temporary directory and byte-compares it with committed `site/`. Manual browser review remains required for responsive layout, keyboard/focus, search, local progress, reduced motion, JavaScript-disabled behavior, offline behavior, and print.
