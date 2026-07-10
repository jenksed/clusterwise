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

Learning-architecture validation checks unique capability and sequence IDs, contiguous sequence order, valid capability references, one occurrence per primary step, available-versus-planned truthfulness, complete audit and lifecycle coverage, stable-stage learner evidence, and unexecuted-lab stage limits. It warns when a lesson exceeds the four-callout budget or places visible callouts back to back.

`scripts/generate_learning_audit.py --check` ensures the unit audit and lifecycle snapshot match the current content tree. Run the generator without `--check` after adding, removing, or materially changing content, then review its dispositions rather than accepting them mechanically.
