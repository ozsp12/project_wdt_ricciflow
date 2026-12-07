# PNG figures

The six PNG files in this root-level directory are the canonical illustrations used by the current manuscript. They were rendered at 300 dpi from the archived vector originals, preserving the supplied content and page bounds. The manuscript reads these PNG files; illustration PDFs are not retained in this directory.

Both figure-generation scripts in `src/` write PNG files at 300 dpi to `figures/generated/`. These regenerated images are separate from the six canonical illustrations. The numerical workflow is described in `src/README.md`; the current caption qualifications remain in `paper/revision_report.md`.

Tensor-component displays and mathematical calculation reports belong in `calculations/`, including when the rendered result is a PDF. Raw numerical arrays belong in `data/`, and exported numerical tables belong in `tables/`. The manuscript itself remains a PDF under `paper/`.
