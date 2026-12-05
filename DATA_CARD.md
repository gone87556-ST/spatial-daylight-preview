# Data card

[中文](DATA_CARD.zh-CN.md) · [Project overview](README.md)

## Sample

*Spatial Daylight Preview* v0.1 contains three Radiance snapshots of a 3.00 m × 3.40 m room with a south-facing window under Nanjing typical meteorological year (TMY) conditions. The horizontal workplane is 0.75 m above the floor. Along the south wall, the window opening extends from x = 0.75 to 2.25 m, measured from the southwest inside corner. The date identifies a day in the TMY. Each snapshot covers 672 cells, for 2,016 rows in total. Most cells are 0.125 m on a side. Cells at the edge are clipped to the room boundary.

The three snapshots show the sunlit patch moving across the room and allow readers to recalculate area-weighted illuminance. Annual metrics require a longer time series. [Download the sample CSV](data/workplane.csv)

## CSV fields

| Column | Definition |
| --- | --- |
| `tmy_month_day` | Month and day in MM-DD format, stored as a text label. |
| `local_time` | Local standard time (UTC+08:00) in HH:MM. Each time represents one snapshot. |
| `cell_id` | Integer ID within the sample. A cell keeps the same ID across the three snapshots. |
| `x_min_m`, `y_min_m`, `x_max_m`, `y_max_m` | Cell bounds in metres from the southwest inside corner. The x-axis points east and the y-axis north. |
| `area_m2` | Actual cell area in m², including the clipped edge row. |
| `total_lux` | Mean total illuminance over the cell in lx, rounded to 0.01 lx. |

## Workplane and patch means

To calculate the mean over the room or a patch, multiply each cell’s total illuminance by its actual area, sum these products, and divide by the sum of the cell areas.

| Local time | Workplane area | Area-weighted room mean |
| --- | ---: | ---: |
| 09:30 | 10.20 m² | 3,798.40 lx |
| 12:30 | 10.20 m² | 8,502.04 lx |
| 15:30 | 10.20 m² | 3,211.17 lx |

The two bars at each time show mean total illuminance in symmetric 0.50 m × 0.50 m patches west and east of the window centreline. Both span y = 0.50–1.00 m. Patch A spans x = 0.25–0.75 m and patch B spans x = 2.25–2.75 m. Each bar uses the area-weighted mean of all 16 cells in the patch, rounded to the nearest lux. [Compare the two patches](figures/two_positions.png)

## Source and verification

The sample comes from the project's first set of single-storey room simulations using Radiance. The source room belongs to the training partition. It passed independent reference checks at three other scheduled times. Verification of the three published snapshots covered the source rows’ committed status, the units and identity of the total-illuminance channel, the source file checksum, the actual cell areas and agreement with the stored room means before rounding. The three published frames were assessed through the export checks alone. Both illuminance figures were plotted from this CSV.

SHA-256 checksum for `data/workplane.csv`

```text
c153eb557536668653bc2c0ec085b891855494c3149b7ddcd6f46562578c33c1
```

## Use and attribution

This preview is shared for public viewing. Please contact Tong Si for permission before reusing the sample data, figures or plotting script in another project. When citing the sample, credit *Spatial Daylight Preview*, v0.1, Professor Qiao Wang’s research group, Southeast University. [Project team](TEAM.md) · [Contact Tong Si](mailto:st416@seu.edu.cn)
