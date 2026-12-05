# Spatial Daylight Preview · v0.1

**Sample.** One simulated 3.00 m × 3.40 m room with a south-facing window, under Nanjing typical meteorological year (TMY) conditions. The horizontal workplane is 0.75 m above the floor. The window opening extends from 0.75 to 2.25 m along the south wall. Three frames illustrate a patch of sunlight moving across the room. The date identifies a day in a representative weather year, not a measurement campaign.

**样本。** 一间南向房间，三个代表时刻，数据来自物理仿真。每个时刻有 672 个工作面单元，共 2,016 行。单元边长通常为 0.125 m，边缘按房间尺寸裁切。数据适合绘制这一天的三幅照度图、练习面积加权计算。全年采光指标需要更长的时间覆盖。

| CSV column | Definition |
|---|---|
| `tmy_month_day` | Month and day in MM-DD format, treated as a text label. |
| `local_time` | Representative local standard time (UTC+08:00), in HH:MM. Each value is a snapshot. |
| `cell_id` | Sample-local integer. The same ID identifies the same cell across all three times. |
| `x_min_m`, `y_min_m`, `x_max_m`, `y_max_m` | Bounds in metres from the southwest inside corner. The x-axis points east and the y-axis points north. |
| `area_m2` | Actual cell area in m², including the clipped edge row. |
| `total_lux` | Mean total illuminance across the cell in lx, rounded to 0.01 lx. |

**Source and quality.** The sample comes from the project's first set of single-storey room simulations using a Radiance-based workflow. The source room was in the training partition and passed its three scheduled independent reference checks. Those checks used other times. For the three preview frames, the export checks covered committed source rows, units and total-channel identity, source-file checksum, actual cell areas and agreement with the stored room means before rounding. The three individual frames have no separate independent validation score.

**来源与质量。** 来源房间属于训练集，已通过另外三个预选时刻的独立抽检。本包展示时刻与当时的抽检时刻不同。导出时核对了源文件校验值、时刻提交状态、总照度通道、实际面积及聚合结果。图片完全由随包 CSV 绘制。

| Local time | Total workplane area | Area-weighted room mean |
|---|---:|---:|
| 09:30 | 10.20 m² | 3,798.40 lx |
| 12:30 | 10.20 m² | 8,502.04 lx |
| 15:30 | 10.20 m² | 3,211.17 lx |

**Two workplane patches / 两处工作面取样。** The comparison figure uses two 0.50 m × 0.50 m patches chosen to illustrate the change in illuminance across the room. Both span y = 0.50–1.00 m. Patch A spans x = 0.25–0.75 m and B spans x = 2.25–2.75 m. Each mean uses all 16 cells in its square, weighted by actual cell area and rounded to the nearest lux for display. A、B 是为展示光斑移动而选取的西、东两块对称区域，图中的柱高表示每块区域的平均总照度。

**File verification.** SHA-256 of `data/workplane.csv`:

```text
c153eb557536668653bc2c0ec085b891855494c3149b7ddcd6f46562578c33c1
```

## Use and attribution · 使用与署名

本预览用于公开展示研究示例。如需在其他项目中复用示例数据、图片或绘图脚本，请先联系司彤取得授权。引用本示例时，请注明 *Spatial Daylight Preview* v0.1，东南大学王桥教授课题组。[st416@seu.edu.cn](mailto:st416@seu.edu.cn)

This preview is shared for public viewing. Please contact Tong Si for permission before reusing the sample data, figures or plotting script in another project. When citing the sample, credit *Spatial Daylight Preview*, v0.1, Professor Qiao Wang’s research group, Southeast University. [Project team and contact](TEAM.md#english)
