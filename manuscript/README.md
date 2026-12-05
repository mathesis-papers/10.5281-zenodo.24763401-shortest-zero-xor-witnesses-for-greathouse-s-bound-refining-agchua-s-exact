# Shortest zero-XOR witnesses for Greathouse's bound

Build the LaTeX source with Tectonic 0.17.0 (`tectonic note.tex`), or run `pdflatex note.tex` twice with Latin Modern, the AMS packages, `hyperref`, and `xurl` available. References are inline; BibTeX is not needed. The note is licensed under CC BY 4.0.

`python3 verify.py` checks endpoints, total subset counts, and shortest lengths and counts for starters 0 through 512. To compare with the public [A359506 b-file](https://oeis.org/A359506/b359506.txt), download it and run `python3 verify.py --table b359506.txt`. This compares endpoints for 0 through 65537 and gaps for 1 through 65537.

The pinned Lean link in the note gives existence, global minimality and the upper bound in `result` and the positive exact-minimum families in `regular_least` and `power_least`. The equality and shortest-witness classifications, gap and subset-count corollaries, and related sequence identities have written proofs. The finite checks test the stated ranges and are not premises of those proofs.
