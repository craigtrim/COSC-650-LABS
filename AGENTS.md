# COSC-650 public labs

This repository owns the eight student starter notebooks and their faithful HTML readers for COSC-650 (#65), plus the optional token notebook `week-00/claude_pro_token.ipynb` and its reader (https://github.com/craigtrim/COSC-650-CORE/issues/3). The token notebook isn't one of the eight starters; `checks/validate_notebooks.py` checks it separately. The permanent checkout is `D:\git\cosc\650\content\labs`, origin `https://github.com/craigtrim/COSC-650-LABS.git`. Read the workspace and course instructions before changing sources.

## Ownership

- `week-01/` through `week-08/` contain the maintained starters. The private course master in `../master` owns assignment pages, discussions, instructor solutions and execution evidence.
- The published `cosc-650-core` package is developed in `../core`. Use its existing adapter API; do not copy the adapter into notebooks or bootstrap from a private sibling checkout.
- Install the latest published package with `%pip install -q --upgrade cosc-650-core`, without a version pin. Keep weekly dependencies explicit. Preserve package versions in release metadata and record actual installed versions during validation.
- Public material must not contain instructor solutions, student records, credentials or private completed validation copies. Keep student TODOs unfinished.

## Authoring and validation

- Edit notebook cells and teaching prose directly. Scripts, templates and registries must not compose or rewrite course content. Faithful nbconvert export and metadata/output clearing are permitted when cell source is preserved.
- Keep setup explanations in the Markdown immediately before the relevant code. Preserve approved examples, prompts, case counts, metrics and rubric boundaries. Infrastructure changes do not authorize completing student work.
- Weeks 1 and 2 remain free of hosted model calls. Weeks 3 through 8 use each student's own subscription through Claude Code. Preserve missing-secret handling, billing isolation, model metadata and labeled fixture/blocked paths.
- The paired HTML reader must come from Jupyter nbconvert, preserving cells and outputs. Do not replace it with a simulated notebook renderer.
- A local check or replay demonstration does not establish hosted Colab execution. The private master's validation matrix identifies actual runtime, package/import provenance, notebook commit, execution mode, outputs and failures for each week.
- Keep notebook output empty in maintained starters. Publish only reviewed worked-example output on a dedicated validation branch; completed exercise evidence stays private.
- Use `gh` for GitHub. Public delivery and live calls require the assigned task's authorization. The #65 n2n invocation authorizes its defined publication and bounded hosted validation.
- Follow the workspace's owned D: temporary-storage and cleanup rules. Preserve unrelated working changes and use isolated worktrees for issue implementation.
