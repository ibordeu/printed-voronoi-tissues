"""Plot a BigWarp deformation field in physical units (mm), with the cut marked.
BigWarp stores, for each point of the FIXED image, the vector pointing to the
corresponding point of the MOVING image. Therefore:
  fixed = pre-cut,  moving = post-cut  ->  the field IS the displacement pre -> post (sign = +1)
  fixed = post-cut, moving = pre-cut   ->  the field must be inverted               (sign = -1)
The pixel size is read from the resolution tag of the TIFF file."""
import numpy as np
import matplotlib
matplotlib.use("Agg")                      # remove this line to use plt.show() interactively
import matplotlib.pyplot as plt
from tifffile import TiffFile

# ------------------------- user parameters -------------------------
tif_path    = r"bigwarp_dfield.tif"
fixed_image = "pre"        # which photograph was the FIXED image in BigWarp: "pre" or "post"
cut_xy_mm   = (25.0, 51.0) # position of the cut (x, y) in mm, y measured from the top; None to omit
step        = 50           # plot every Nth vector
arrow_gain  = 4.0          # arrows are drawn this many times longer than true scale
out         = "displacement_field_mm.png"   # use .svg or .pdf for vector output
# -------------------------------------------------------------------
plt.rcParams["svg.fonttype"] = "none"      # keep text editable in SVG output

if fixed_image not in ("pre", "post"):
    raise ValueError('fixed_image must be "pre" or "post"')
sign = 1.0 if fixed_image == "pre" else -1.0

with TiffFile(tif_path) as t:
    arr = t.asarray().astype(float)
    num, den = t.pages[0].tags["XResolution"].value
if arr.ndim == 3 and arr.shape[-1] == 2:   # accept (H, W, 2) as well as (2, H, W)
    arr = np.moveaxis(arr, -1, 0)
if arr.ndim != 3 or arr.shape[0] != 2:
    raise ValueError(f"Unexpected TIFF shape {arr.shape}. Expected (2,H,W) or (H,W,2).")
mm = den / num                             # mm per pixel
ux, uy = sign * arr[0], sign * arr[1]      # displacement from pre-cut to post-cut
H, W = ux.shape
mag = np.hypot(ux, uy)

X, Y = np.meshgrid(np.arange(W) * mm, np.arange(H) * mm)
s = (slice(step // 2, None, step), slice(step // 2, None, step))

fig, ax = plt.subplots(figsize=(5.2, 8))
im = ax.imshow(mag, extent=[0, W * mm, H * mm, 0], cmap="viridis", vmin=0)
ax.quiver(X[s], Y[s], ux[s], uy[s], angles="xy", scale_units="xy", scale=1.0 / arrow_gain,
          color="white", width=0.004)
# reference arrow above the axes (same gain as the field)
if cut_xy_mm is not None:
    ax.plot(*cut_xy_mm, marker="x", color="red", ms=10, mew=2.5, ls="none")
ax.set_xlim(0, W * mm); ax.set_ylim(H * mm, 0); ax.set_aspect("equal")
ax.set_xlabel("x (mm)"); ax.set_ylabel("y (mm)")
ref = "pre-cut" if fixed_image == "pre" else "post-cut"
ax.set_title(f"Displacement pre-cut to post-cut\n(positions in the {ref} image)", fontsize=10, pad=22)
cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.03)
cb.set_label("Displacement magnitude (mm)")
fig.tight_layout()
fig.savefig(out, dpi=200, bbox_inches="tight")

print(f"fixed image: {fixed_image}-cut (sign {sign:+.0f}); pixel size {mm:.4f} mm; "
      f"field of view {W*mm:.1f} x {H*mm:.1f} mm")
print(f"ux {ux.min():.2f} to {ux.max():.2f} mm; uy {uy.min():.2f} to {uy.max():.2f} mm; max |u| {mag.max():.2f} mm")
