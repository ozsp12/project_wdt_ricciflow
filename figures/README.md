# PNG figures

The six PNG files in this root-level directory are 300 dpi copies of the manuscript illustrations, rendered from the original vector PDFs while preserving their content and page bounds. The corrected manuscript and journal package use the vector PDFs in [`../paper/figs/`](../paper/figs/). This directory retains PNGs for convenient viewing and reuse.

Both figure-generation scripts in `src/` write PNG files at 300 dpi to `figures/generated/`. Those regenerated images are separate from the six supplied illustrations. The numerical workflow is described in [`../src/README.md`](../src/README.md); captions and curvature conventions are stated directly in the corrected manuscript.

Tensor-component displays and mathematical calculation reports belong in `calculations/`, including when the rendered result is a PDF. Raw numerical arrays belong in `data/`, and exported numerical tables belong in `tables/`. The manuscript and submission package are in `paper/`.
