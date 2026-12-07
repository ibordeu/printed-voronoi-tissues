# Printed Voronoi tissues: a hands-on model for teaching tissue mechanics

This repository contains everything needed to run a hands-on classroom activity on
the mechanics of epithelial tissues: the 3D-printable designs, the activity protocol
(in English and Spanish), and a script with example data for the image-analysis part.

In the activity, flexible 3D-printed Voronoi lattices stand in for an epithelial
tissue, with the printed struts playing the role of cell-cell junctions. Participants
hang a lattice from a stand, load it with weights, and cut individual struts with
pliers to mimic a laser micro-ablation. By measuring how each cut opens, they explore
how stress is distributed in a tissue, why it is anisotropic, how far the effect of a
cut reaches, and how tissue architecture changes the picture.

The activity takes about 90 minutes, requires no prior knowledge of mechanics, and
was developed for the EMBO Practical Course *Optics, Forces & Development*
(Universidad de Chile, Santiago, January 2026).

> **Reference.** The activity is described in detail in:
> *Printed Voronoi tissues: a hands-on physical model for teaching epithelial mechanics
> and laser ablation* (manuscript in preparation). <!-- TODO: add authors, journal and DOI once available -->

## Contents

```
0.Designs/
    tissue_homogeneous_editable.f3d            Homogeneous tissue, editable design (Fusion 360)
    tissue_homogeneous_for_3dprint.stl         Homogeneous tissue, ready to print
    tissue_homogeneous_blueprint.pdf           Homogeneous tissue, dimensioned drawing
    tissue_heterogeneous_editable.f3d          Heterogeneous tissue, editable design (Fusion 360)
    tissue_heterogeneous_for_3dprint.stl       Heterogeneous tissue, ready to print
    tissue_support_editable.f3d                Rigid support, editable design (Fusion 360)
    tissue_support_for_3dprint.stl             Rigid support, ready to print
    tissue_support_blueprint.pdf               Rigid support, dimensioned drawing
1.Activity_Protocol_English.docx               Step-by-step protocol for participants (English)
1.Protocolo_Actividad_Espanol.docx             Step-by-step protocol for participants (Spanish)
2.Script and mock data/
    plot_displacements_mm.py                   Plots the displacement field produced by a cut
    bigwarp dfield.tif                         Example deformation field exported from BigWarp
    im_pre_cut.png                             Example image of the loaded tissue before the cut
    im_post_cut.png                            Example image of the loaded tissue after the cut
```

## 1. Printing the models

Each working group needs **one homogeneous tissue, one heterogeneous tissue and two
rigid supports**. Tissues are cut during the activity and cannot be reused, so print
one set per group and per session.

| Part | File | Material | Notes |
|---|---|---|---|
| Homogeneous tissue | `tissue_homogeneous_for_3dprint.stl` | TPU (flexible) | 100% infill, low speed (we used 30 mm/s) |
| Heterogeneous tissue | `tissue_heterogeneous_for_3dprint.stl` | TPU (flexible) | 100% infill, low speed (we used 30 mm/s) |
| Rigid support (x2) | `tissue_support_for_3dprint.stl` | PLA | 100% infill; print upright so that no support material is placed inside the slot that holds the tissue |

The tissues are 1 mm thick with struts about 1 mm wide; see the blueprints for all
dimensions. We printed on a Creality Ender 3 V3 KE, using black TPU for better
contrast in photographs. One tissue uses about 14 g of filament and takes about
90 minutes to print at the speed above.

The `.f3d` files can be opened and modified in Autodesk Fusion 360. The Voronoi
patterns were generated with the *Voronoi Sketch Generator* add-in (curved cells,
100 cells, 1 mm gap; relaxation 50 for the homogeneous design and 10 for the
heterogeneous one). Thinner struts or softer materials make the cuts open more
visibly; thicker struts or stiffer materials make the models more durable.

## 2. Running the activity

Follow the protocol (`1.Activity_Protocol_English.docx` or
`1.Protocolo_Actividad_Espanol.docx`). In addition to the printed parts, each group
needs:

- a universal support stand with a clamp
- a hook and a set of weights (at least 2 kg), optionally with a weight holder and a balance
- wire-cutting pliers (nail clippers work well)
- a Vernier calliper and a ruler
- a sheet of white paper as background
- a mobile phone with a tripod
- a notebook

**Safety.** The pliers have sharp edges. Cut only the printed struts, keep fingers
clear of the jaws, and hold the tissue, not the weight, while cutting.

## 3. Image analysis (optional)

Part III of the protocol uses two photographs of the loaded tissue, taken before and
after a cut, to compute the displacement field produced by the cut.

1. In [Fiji](https://fiji.sc), set the scale of both photographs using the ruler,
   crop them to the tissue and convert them to 8-bit.
2. Register them with **BigWarp** (Plugins > BigDataViewer > Big Warp), using the
   **pre-cut image as the fixed image** and the **post-cut image as the moving image**,
   and about 20 pairs of landmarks placed on matching vertices.
3. Export the deformation field (File > Export transformation), which produces
   `bigwarp dfield.tif`.
4. Run `plot_displacements_mm.py` to plot the field in millimetres.

The folder `2.Script and mock data` contains an example pair of images and the
resulting deformation field, so the script can be tried without running the
experiment.

### Running the script

Requirements: Python 3 with `numpy`, `matplotlib` and `tifffile`.

```bash
pip install numpy matplotlib tifffile
cd "2.Script and mock data"
python plot_displacements_mm.py
```

The settings are at the top of the script:

| Setting | Meaning |
|---|---|
| `tif_path` | Path to the deformation field exported from BigWarp |
| `fixed_image` | `"pre"` if the pre-cut image was the fixed image in BigWarp (recommended), `"post"` otherwise |
| `cut_xy_mm` | Position of the cut in mm, with y measured from the top of the image; `None` to omit the marker |
| `step` | Plot one arrow every `step` pixels |
| `key_mm`, `arrow_gain` | Length of the reference arrow, and how many times longer than true scale the arrows are drawn |
| `out` | Output file; use `.png`, `.svg` or `.pdf` |

The script reads the pixel size from the TIFF file, so the images must be calibrated
in Fiji before registration. BigWarp stores, for each point of the fixed image, the
vector pointing to the matching point of the moving image; with the pre-cut image as
fixed, this is directly the displacement of each point of the tissue caused by the cut.

## Citation

If you use or adapt this material, please cite the article above.
<!-- TODO: add the full reference and, if the repository is archived, its Zenodo DOI -->

## License

<!-- TODO: choose and add licenses. A common choice is CC BY 4.0 for the designs and
protocols and MIT for the script; add the corresponding LICENSE file(s). -->

## Contact

Ignacio Bordeu, Departamento de Física, Universidad de Chile — ibordeu@uchile.cl

## Acknowledgements

This activity was developed for the EMBO Practical Course *Optics, Forces &
Development*, held at Universidad de Chile, Santiago, Chile, on 7-17 January 2026.
We thank the course participants for their feedback.
