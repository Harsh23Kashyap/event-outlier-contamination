# validate

validate_extension.py is the independent validator. It reads only results/extension-amend1/, PROTOCOL.md and results/freeze.json, imports no package code, recomputes the primary endpoint and verdict, and checks that 6 planted corruptions are rejected. It cannot recompute AUROC itself, because only AUROC values were saved.

`python3 validate/validate_extension.py <out.json>`
