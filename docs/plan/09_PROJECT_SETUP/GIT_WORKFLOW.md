# Git workflow
- `main` holds only the working product. The senior merges `dev` into `main` after checking it.
- Pull requests go into `dev`: green CI, one senior review.
- One branch per phase: `phase/NN-short-name`; fixes: `fix/short-name`.
- Conventional commits. Branch from and rebase on `dev`. Squash merge.
- Migrations are never edited after merge; add a new one.
- A leaked secret is rotated immediately; removing the commit is not enough.
