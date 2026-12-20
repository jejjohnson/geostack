# Crosswalks from classic letters

The letters of the data-assimilation, retrieval (Rodgers 2000), sparse and variational GP and extremes literature are kept on the symbol entries in jejjohnson/geoknowledge, as each entry's `classic` list ("what papers write"): the paper's letter, the source, and the house symbol it maps to.

- Look a paper's letter up with `python -m geokb symbol B` in a geoknowledge checkout, or search the `papers` column of [`notation.tsv`](https://raw.githubusercontent.com/jejjohnson/geoknowledge/main/docs/design/notation.tsv).
- The Lexicon groups every symbol by what papers write (Dictionary › Notation › What papers write), and the [Notation page](https://jejjohnson.github.io/geoknowledge/notation) shows the same column.
- A page that quotes a paper's letter says so once, as "$`\mathbf{B}`$ (Evensen) $`= \boldsymbol{\Sigma}_x`$", and then writes the house symbol.
- A classic letter is never used for its paper meaning on a page of ours; the entry's `never` list names the clashes.
