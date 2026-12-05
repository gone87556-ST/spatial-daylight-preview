"""Recreate the workplane maps and the comparison of two symmetric patches."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.colors import LogNorm
from matplotlib.patches import Rectangle
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

LABELS = {
    "en": {
        "title": "Daylight across a south-facing room",
        "subtitle": "Nanjing typical meteorological year  /  10 February  /  Workplane 0.75 m above the floor",
        "mean": "Mean {mean:,.0f} lx",
        "x": "West to east (m)",
        "y": "Distance from south wall (m)",
        "scale": "Total illuminance (lx)  /  shared log scale",
        "window": "South window opening",
        "share_title": "Where does daylight fall in a south-facing bedroom?",
        "reference": "Radiance reference simulation",
        "north": "N", "A": "A", "B": "B", "patch_unit": "lx",
        "summary": "{hour}  |  {count} cells  |  area-weighted mean {mean:.2f} lx",
    },
    "zh-CN": {
        "title": "南向房间的工作面照度",
        "subtitle": "南京典型气象年  /  2 月 10 日  /  工作面距地面 0.75 m",
        "mean": "全室均值 {mean:,.0f} lx",
        "x": "由西向东的距离（m）",
        "y": "距南墙的距离（m）",
        "scale": "总照度（lx）  /  三图共用对数色标",
        "window": "南窗洞口",
        "share_title": "一天之中，阳光落在南向卧室的哪些位置？",
        "reference": "Radiance 参考仿真",
        "north": "北", "A": "西侧 A", "B": "东侧 B", "patch_unit": "区域平均照度（lx）",
        "summary": "{hour}  |  {count} 个单元  |  全室面积加权均值 {mean:.2f} lx",
    },
}


def chinese_font():
    """Use a locally installed font that covers the Chinese figure labels."""
    preferred = ("Microsoft YaHei", "PingFang SC", "Noto Sans CJK SC",
                 "Source Han Sans SC", "WenQuanYi Zen Hei", "SimHei")
    available = {entry.name for entry in font_manager.fontManager.ttflist}
    required = {ord(char) for value in LABELS["zh-CN"].values() for char in value
                if ord(char) > 127}
    for family in (*preferred, *sorted(available.difference(preferred))):
        if family in available:
            properties = font_manager.FontProperties(family=[family])
            regular = font_manager.findfont(properties, fallback_to_default=False)
            if required.issubset(font_manager.get_font(regular).get_charmap()):
                return family
    raise SystemExit("中文配图需要安装简体中文字体，例如 Noto Sans CJK SC。"
                     " Install a Simplified Chinese font and run the command again.")


def plot_patch_comparison(data, dest, labels=LABELS["en"]):
    # Both 0.50 m squares follow cell boundaries and mirror across the window centre.
    patches = [("A", 0.25, "#ffbd80"), ("B", 2.25, "#a6b8ff")]
    hours = sorted(data.local_time.unique())
    background, ink, muted = "#142b35", "#f6f1e6", "#b7cbd0"
    fig = plt.figure(figsize=(10.5, 3.8), facecolor=background)
    plan = fig.add_axes([0.04, 0.10, 0.28, 0.82], aspect="equal")
    plan.set(xlim=(-0.20, 3.20), ylim=(-0.18, 3.82))
    plan.axis("off")
    plan.add_patch(Rectangle((0, 0), 3, 3.4, facecolor="#203b46",
                             edgecolor=muted, linewidth=1.2))
    for x in (0.5, 1, 1.5, 2, 2.5):
        plan.plot([x, x], [0, 3.4], lw=0.65, color="#34515c")
    for y in (0.5, 1, 1.5, 2, 2.5, 3):
        plan.plot([0, 3], [y, y], lw=0.65, color="#34515c")
    plan.plot([0.75, 2.25], [0, 0], linewidth=4, color="#25c9b1", solid_capstyle="butt")
    plan.annotate(labels["north"], xy=(2.82, 3.32), xytext=(2.82, 2.65), ha="center", va="center",
                  color=ink, fontsize=10, arrowprops=dict(arrowstyle="-|>", color=ink))

    chart = fig.add_axes([0.40, 0.19, 0.57, 0.68], facecolor=background)
    for i, (label, x0, colour) in enumerate(patches):
        plan.add_patch(Rectangle((x0, 0.5), 0.5, 0.5, facecolor=colour, zorder=3))
        plan.text(x0 + 0.25, 0.75, label, ha="center", va="center", color=background,
                  weight="bold", fontsize=15, zorder=4)
        sample = data.loc[(data.x_min_m >= x0) & (data.x_max_m <= x0 + 0.5)
                          & (data.y_min_m >= 0.5) & (data.y_max_m <= 1.0)]
        samples_by_time = sample.groupby("local_time")
        area = samples_by_time.area_m2.sum().reindex(hours)
        if not area.eq(0.25).all():
            raise ValueError(f"Patch {label} must cover 0.25 square metres at every time")
        weighted_lux = (sample.total_lux * sample.area_m2).groupby(sample.local_time).sum()
        means = weighted_lux.reindex(hours) / area
        positions = [h + (i - 0.5) * 0.36 for h in range(len(hours))]
        bars = chart.bar(positions, means, width=0.29, color=colour, label=labels[label])
        chart.bar_label(bars, labels=[f"{v:,.0f}" for v in means],
                        color=ink, fontsize=9.5, padding=4)

    chart.set_xlim(-0.54, len(hours) - 0.46)
    chart.set_ylim(0, 21500)
    chart.set_xticks(range(len(hours)), hours, fontsize=12)
    chart.set_yticks([0, 5000, 10000, 15000, 20000], ["0", "5,000", "10,000", "15,000", "20,000"])
    chart.set_title(labels["patch_unit"], loc="left", color=muted, fontsize=11, pad=8)
    chart.set_axisbelow(True)
    chart.grid(axis="y", color="#39545d", lw=0.7)
    chart.spines[:].set_visible(False)
    chart.tick_params(axis="both", colors=muted, length=0, pad=6)
    chart.legend(loc="lower right", bbox_to_anchor=(1, 1.02), ncol=2,
                 handlelength=1, frameon=False, labelcolor=ink, borderaxespad=0)
    fig.savefig(dest, dpi=160, facecolor=background)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lang", choices=LABELS, default="en", help="Figure language (default: en)")
    language = parser.parse_args().lang
    labels = LABELS[language]
    suffix = "" if language == "en" else f".{language}"
    if language == "zh-CN":
        plt.rcParams["font.family"] = [chinese_font()]
    data = pd.read_csv(ROOT / "data/workplane.csv", dtype={"local_time": str})
    fig = plt.figure(figsize=(11.4, 5.6), facecolor="white")
    grid = fig.add_gridspec(1, 3, left=0.065, right=0.985, bottom=0.25,
                            top=0.76, wspace=0.18)
    title = fig.text(0.063, 0.92, labels["title"],
                     color="#192f40", fontsize=23, weight="bold")
    subtitle = fig.text(0.065, 0.855, labels["subtitle"], color="#354e5c", fontsize=11)
    # The limits enclose all values in the preview. A log scale shows detail
    # both in the back of the room and in the sunlit patch.
    norm = LogNorm(vmin=500, vmax=50000)
    for panel, (hour, frame) in enumerate(data.groupby("local_time", sort=True)):
        ax = fig.add_subplot(grid[0, panel])
        values = frame.pivot(index="y_min_m", columns="x_min_m", values="total_lux").sort_index().sort_index(axis=1)
        x = [*values.columns, frame.x_max_m.max()]
        y = [*values.index, frame.y_max_m.max()]
        mesh = ax.pcolormesh(x, y, values, shading="flat", cmap="inferno", norm=norm)
        mean = (frame.area_m2 * frame.total_lux).sum() / frame.area_m2.sum()
        print(labels["summary"].format(hour=hour, count=len(frame), mean=mean))
        ax.set_title(hour, loc="left", fontsize=14, weight="bold", color="#192f40")
        ax.set_title(labels["mean"].format(mean=mean), loc="right", fontsize=9, color="#354e5c")
        ax.set_aspect("equal")
        ax.set_xticks([0, 1, 2, 3]); ax.set_yticks([0, 1, 2, 3])
        ax.set_xlabel(labels["x"], fontsize=9)
        if panel == 0:
            ax.set_ylabel(labels["y"], fontsize=9)
        ax.tick_params(labelsize=8, length=3)
        # Horizontal extent of the physical window opening on the south wall.
        ax.plot([0.75, 2.25], [0, 0], color="#25c9b1", linewidth=5,
                solid_capstyle="butt", clip_on=False, zorder=3)
    color_ax = fig.add_axes([0.095, 0.105, 0.46, 0.018])
    colorbar = fig.colorbar(mesh, cax=color_ax, orientation="horizontal")
    colorbar.locator = FixedLocator([500, 1000, 5000, 10000, 50000])
    colorbar.formatter = FuncFormatter(lambda value, _: f"{value:,.0f}")
    colorbar.update_ticks()
    colorbar.ax.xaxis.set_minor_locator(NullLocator())
    colorbar.ax.tick_params(labelsize=8)
    colorbar.ax.set_title(labels["scale"], loc="left", fontsize=9)
    fig.add_artist(plt.Line2D([0.67, 0.72], [0.114, 0.114], transform=fig.transFigure,
                              color="#25c9b1", linewidth=5, solid_capstyle="butt"))
    fig.text(0.735, 0.105, labels["window"], fontsize=10, color="#354e5c")
    dest = ROOT / "figures" / f"workplane{suffix}.png"
    dest.parent.mkdir(exist_ok=True)
    fig.savefig(dest, dpi=180, facecolor="white")
    # Reuse the maps and colour scale for the 2:1 repository share image.
    fig.set_size_inches(12.8, 6.4)
    title.set_text(labels["share_title"])
    subtitle.set_text(labels["reference"] + "  /  " + subtitle.get_text())
    fig.savefig(dest.with_name(f"social-preview{suffix}.png"), dpi=100, facecolor="white")
    plt.close(fig)
    plot_patch_comparison(data, dest.with_name(f"two_positions{suffix}.png"), labels)


if __name__ == "__main__":
    main()
