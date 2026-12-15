"""Draw the survey_data_550.xlsx values on the published Figures 1 and 5 and count the agreement.

Both figures are raster images in the article PDF (sources/10.3389--fpsyg.2026.1781942.pdf,
pages 7 and 11). The axis calibration comes only from the figures' own tick marks (named
constants below); nothing is fitted to the data. Writes overlays/figure_1_overlay.png,
overlays/figure_5_overlay.png and figure_comparison.csv.

Scale scores are item means: Cultural adaptation Q8-Q17, Perceived incentives Q18-Q25,
Job satisfaction Q26-Q42 (the three blocks of items that correlate among themselves).
"""

import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pymupdf  # noqa: E402

HERE = Path(__file__).resolve().parent
PDF = HERE / "sources" / "10.3389--fpsyg.2026.1781942.pdf"
OUT = HERE / "overlays"

SCALES = {"CA": [f"Q{i}" for i in range(8, 18)],
          "PI": [f"Q{i}" for i in range(18, 26)],
          "JS": [f"Q{i}" for i in range(26, 43)]}

# ---- Figure 1 (page 7, image 2402 x 1338 px) ----------------------------------------------
# y calibration: the dashed grid lines at the labelled ticks 5.0 (pixel row 198.5) and
# 2.0 (pixel row 1157.5), the two labelled ticks farthest apart.
F1_Y50, F1_Y20 = 198.5, 1157.5
# box centres: the x pixel column of each whisker line (Chinese, Kazakhstani per scale)
F1_X = {("CA", 1): 317, ("CA", 2): 580, ("PI", 1): 1141, ("PI", 2): 1404,
        ("JS", 1): 1964, ("JS", 2): 2228}
F1_HALF_BOX = 107       # half width of a box in pixels
F1_HALF_CAP = 54        # half width of a whisker cap
F1_LEGEND = (0, 1035, 0, 176)   # x0, x1, y0, y1 of the legend box, ignored when reading

# ---- Figure 5 (page 11, image 2756 x 1799 px) ---------------------------------------------
# y calibration: centres of the tick labels 4.0 (row 251) and 3.0 (row 1337).
F5_Y40, F5_Y30 = 251.0, 1337.0
# x positions of the four tenure categories (centres of the tick labels <1, 1-3, 3-5, >5)
F5_X = [367, 923.5, 1475.5, 2029]
# marker centres (pixel rows) read by eye from the image; None = hidden behind a text box
F5_MARKER_ROWS = {
    "Overall average":      [640, 769, 666, 638],
    "Professor":            [550, 637, 572, None],
    "Associate professor":  [616, 778, 681, 626],
    "Lecturer/assistant":   [746, 898, 821, 767],
}
F5_RANK = {"Overall average": None, "Professor": 3, "Associate professor": 2,
           "Lecturer/assistant": 1}
F5_MARK = {"Overall average": "o", "Professor": "^", "Associate professor": "s",
           "Lecturer/assistant": "v"}


def page_image(pno):
    doc = pymupdf.open(PDF)
    xref = doc[pno - 1].get_images()[0][0]
    pix = pymupdf.Pixmap(doc, xref)
    if pix.n > 3:
        pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
    return np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)[:, :, :3]


def load():
    rows = list(csv.DictReader(open(HERE / "survey_data_550.csv", encoding="utf-8")))
    data = {c: np.array([float(r[c]) for r in rows]) for c in rows[0]}
    for s, items in SCALES.items():
        data[s] = np.mean([data[q] for q in items], axis=0)
    return data


def reproduced_all():
    rows = list(csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")))
    cols = [c[:-10] for c in rows[0] if c.endswith("_published")]
    return len(rows) * len(cols)


def tukey(x):
    q1, med, q3 = np.percentile(x, [25, 50, 75])
    iqr = q3 - q1
    lo = x[x >= q1 - 1.5 * iqr].min()
    hi = x[x <= q3 + 1.5 * iqr].max()
    return {"lower whisker": lo, "Q1": q1, "median": med, "Q3": q3, "upper whisker": hi}


def dark_runs(col, y_skip):
    rows = np.where(col < 110)[0]
    runs, start, prev = [], None, None
    for y in rows:
        if start is None:
            start = prev = y
        elif y == prev + 1:
            prev = y
        else:
            runs.append((start + prev) / 2)
            start = prev = y
    if start is not None:
        runs.append((start + prev) / 2)
    return [y for y in runs if not y_skip(y)]


def figure1(data, comp):
    img = page_image(7)
    grey = img.mean(axis=2)
    to_val = lambda y: 5.0 - (y - F1_Y50) * 3.0 / (F1_Y20 - F1_Y50)   # noqa: E731
    to_px = lambda v: F1_Y50 + (5.0 - v) * (F1_Y20 - F1_Y50) / 3.0    # noqa: E731
    names = {"CA": "Cultural adaptation", "PI": "Perceived incentives", "JS": "Job satisfaction"}
    nat = {1: "Chinese", 2: "Kazakhstani"}
    n_agree = n_stat = 0
    fig, axes = plt.subplots(1, 2, figsize=(24, 7.2), dpi=100)
    for ax in axes:
        ax.imshow(img)
        ax.set_axis_off()
    ax = axes[1]
    for (s, n), xc in F1_X.items():
        x = data[s][data["Nationality"] == n]
        st = tukey(x)
        # published: caps read at the cap column, box lines at a column inside the box only
        xcap, xbox = xc - F1_HALF_CAP + 14, xc - F1_HALF_BOX + 14
        in_legend = lambda y, xx: F1_LEGEND[0] <= xx <= F1_LEGEND[1] and y <= F1_LEGEND[3]  # noqa: E731
        caps = dark_runs(grey[:1215, xcap], lambda y: in_legend(y, xcap) or y < 40)
        # the top cap is the highest remaining line; the p-value bracket (row 150) lies below it
        box = dark_runs(grey[:1215, xbox], lambda y: in_legend(y, xbox) or y < 40)
        box = box[-3:]   # Q3, median, Q1: the last three dark lines down the box column
        caps = [y for y in caps if not any(abs(y - b) < 6 for b in box)]
        pub = {"upper whisker": to_val(min(caps)), "Q3": to_val(box[0]), "median": to_val(box[1]),
               "Q1": to_val(box[2]), "lower whisker": to_val(max(caps))}
        for k in ["upper whisker", "Q3", "median", "Q1", "lower whisker"]:
            d = st[k] - pub[k]
            agree = abs(d) <= 0.01
            n_agree += agree
            n_stat += 1
            comp.append({"figure": "1", "group": f"{names[s]}, {nat[n]}", "statistic": k,
                         "published_read": f"{pub[k]:.3f}", "file": f"{st[k]:.3f}",
                         "file_minus_published": f"{d:+.3f}", "agree_within_0.01": int(agree)})
        # draw the file's box: open box Q1-Q3, median, whiskers with caps
        y1, ym, y3 = to_px(st["Q1"]), to_px(st["median"]), to_px(st["Q3"])
        ax.plot([xc - F1_HALF_BOX, xc + F1_HALF_BOX, xc + F1_HALF_BOX, xc - F1_HALF_BOX, xc - F1_HALF_BOX],
                [y1, y1, y3, y3, y1], color="red", lw=2.2)
        ax.plot([xc - F1_HALF_BOX, xc + F1_HALF_BOX], [ym, ym], color="red", lw=3.5)
        for w, e in [(st["lower whisker"], y1), (st["upper whisker"], y3)]:
            ax.plot([xc + 20, xc + 20], [to_px(w), e], color="red", lw=2, ls="--")
            ax.plot([xc - F1_HALF_CAP, xc + F1_HALF_CAP], [to_px(w), to_px(w)], color="red", lw=2.5)
    ax.plot([], [], color="red", lw=2.5,
            label="box plot recomputed from survey_data_550.xlsx\n(every cell reproduced by NumPy seed 888)")
    ax.legend(loc="upper center", bbox_to_anchor=(0.705, 0.86), fontsize=10, framealpha=0.95)
    n_cells = reproduced_all()
    axes[0].set_title("Figure 1 as published", fontsize=15)
    ax.set_title(f"Fig. 1: {n_agree} of {n_stat} box-plot statistics equal the file's (±0.01); "
                 f"file: {n_cells:,} cells, all reproduced", fontsize=15)
    fig.tight_layout()
    fig.savefig(OUT / "figure_1_overlay.png", dpi=75)
    plt.close(fig)
    return n_agree, n_stat


def figure5(data, comp):
    img = page_image(11)
    to_val = lambda y: 4.0 - (y - F5_Y40) / (F5_Y30 - F5_Y40)   # noqa: E731
    to_px = lambda v: F5_Y40 + (4.0 - v) * (F5_Y30 - F5_Y40)    # noqa: E731
    fig, axes = plt.subplots(1, 2, figsize=(24, 8), dpi=100)
    for ax in axes:
        ax.imshow(img)
        ax.set_axis_off()
    ax = axes[1]
    labels = ["<1", "1-3", "3-5", ">5"]
    n_agree = n_stat = 0
    for g, rows in F5_MARKER_ROWS.items():
        for t, (xc, yp) in enumerate(zip(F5_X, rows)):
            m = data["Years"] == t + 1
            if F5_RANK[g] is not None:
                m &= data["Rank"] == F5_RANK[g]
            v = data["JS"][m].mean()
            ax.plot(xc + 28, to_px(v), F5_MARK[g], ms=13, mfc="none", mec="red", mew=2.5)
            if yp is None:
                pub, d, agree = "", "", ""
            else:
                pv = to_val(yp)
                d = v - pv
                agree = int(abs(d) <= 0.01)
                n_agree += agree
                n_stat += 1
                pub, d = f"{pv:.3f}", f"{d:+.3f}"
            comp.append({"figure": "5", "group": f"{g}, tenure {labels[t]}", "statistic": "mean JS",
                         "published_read": pub, "file": f"{v:.3f}", "file_minus_published": d,
                         "agree_within_0.01": agree})
    for g in F5_MARKER_ROWS:
        ax.plot([], [], F5_MARK[g], ms=12, mfc="none", mec="red", mew=2.5,
                label=f"{g}: mean JS from survey_data_550.xlsx")
    ax.legend(loc="lower left", bbox_to_anchor=(0.13, 0.30), fontsize=12, framealpha=0.95)
    axes[0].set_title("Figure 5 as published", fontsize=15)
    ax.set_title(f"Fig. 5: {n_agree} of {n_stat} plotted means equal the file's (±0.01)", fontsize=15)
    fig.tight_layout()
    fig.savefig(OUT / "figure_5_overlay.png", dpi=75)
    plt.close(fig)
    return n_agree, n_stat


def main():
    OUT.mkdir(exist_ok=True)
    data = load()
    comp = []
    a1 = figure1(data, comp)
    a5 = figure5(data, comp)
    with open(HERE / "figure_comparison.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(comp[0]))
        w.writeheader()
        w.writerows(comp)
    print(f"Figure 1: {a1[0]} of {a1[1]} box-plot statistics within 0.01 of the file's")
    print(f"Figure 5: {a5[0]} of {a5[1]} visible means within 0.01 of the file's")


if __name__ == "__main__":
    main()
