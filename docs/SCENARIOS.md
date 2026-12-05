# Representative residential scenes · 住宅采光代表场景

[中文](#中文) · [English](#english)

## 中文

四个工况各选一组真实建模记录。工况 1 的房间与首页采光图对应；工况 2 和 3 可以逐行比较同一平面；工况 4 选自已完成几何核验的代表模型。下表中的面宽、进深均为室内净尺寸，层高指相邻两层楼面之间的高度。

| 工况 | 房间或目标楼 | 本条记录展示的条件 |
| --- | --- | --- |
| 1 · 南向卧室基线 | 3.00 × 3.40 m 卧室 | 正南单窗，无邻楼遮挡。[三个时刻的工作面照度图](../figures/workplane.png) · [数据与单位](../DATA_CARD.md) |
| 2 · 层高对照 | 同一 3.00 × 3.40 m 卧室 | 层高 3.00 m，复用工况 1 的基线房间。 |
| 2 · 层高对照 | 同一 3.00 × 3.40 m 卧室 | 层高 3.30 m，保留相同平面与南窗。 |
| 3 · 邻楼对照 | 11 层目标楼，逐层布置同一双人卧室 | 南侧无邻楼，作为逐层比较的基线。 |
| 3 · 邻楼对照 | 同一目标楼和卧室 | 南侧一栋 6 层邻楼，正对目标楼。 |
| 3 · 邻楼对照 | 同一目标楼和卧室 | 同一栋 6 层邻楼向东错开，与上一行保持相同的南北外墙净距。 |
| 4 · 两面采光 | 矩形客厅 | 东墙、北墙均开窗。 |
| 4 · 高侧窗 | 矩形独立厨房 | 东墙设高侧横窗。 |
| 4 · 低窗与防护 | 切角客餐厅 | 南墙设近落地组合窗，窗边有防坠竖杆。 |

公开的逐单元照度 CSV 对应第一行的三个时刻。其余行展示几何与对照条件。工况 3 每一行代表一栋目标楼及其周边条件，沿楼高可比较各层的房间。[下载示例 CSV](../data/workplane.csv) · [建模依据](MODELLING_REFERENCES.md#中文) · [返回项目首页](../README.zh-CN.md)

## English

These records come from four sets of parametric residential models. The first bedroom is the one shown on the project homepage. Settings 2 and 3 keep the room plan fixed within each comparison. The three examples in Setting 4 have been modelled and their geometry checked. Room dimensions are clear internal dimensions. Storey height is measured from one floor to the next.

| Setting | Room or target building | Modelled condition |
| --- | --- | --- |
| 1 · South-facing baseline | 3.00 × 3.40 m bedroom | One south-facing window, with no neighbouring building. [Workplane maps at three times](../figures/workplane.png) · [Data and units](../DATA_CARD.md) |
| 2 · Storey height | Same 3.00 × 3.40 m bedroom | A 3.00 m storey height. This record reuses the baseline room from Setting 1. |
| 2 · Storey height | Same 3.00 × 3.40 m bedroom | A 3.30 m storey height with the same floor plan and south window. |
| 3 · Neighbouring building | 11-storey target building with the same double bedroom on each floor | No building to the south. This supplies a baseline at each floor level. |
| 3 · Neighbouring building | Same target building and bedroom | A six-storey neighbour stands directly opposite, to the south. |
| 3 · Neighbouring building | Same target building and bedroom | The same six-storey neighbour is shifted east. The north–south gap between exterior walls is the same as in the preceding row. |
| 4 · Windows on two walls | Rectangular living room | Windows on the east and north walls. |
| 4 · High-level window | Rectangular enclosed kitchen | A high horizontal window in the east wall. |
| 4 · Low glazing and a guard | Living/dining room with a chamfered corner | A south-facing window assembly with a low sill and vertical guard bars. |

The public cell-level illuminance CSV covers three snapshots from the first row. The other rows describe geometry and comparison conditions. Each Setting 3 row represents a whole target building and its surroundings, with a room to examine on each floor. [Download the sample CSV](../data/workplane.csv) · [Modelling references](MODELLING_REFERENCES.md#english) · [Project overview](../README.md)
