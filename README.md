# Predicting a year of indoor daylight with physics-informed AI

[中文](README.zh-CN.md) · [Sample data](data/workplane.csv) · [Data card](DATA_CARD.md) · [Research team](TEAM.md#english)

On a winter afternoon, a seat by a reading-room window may spend hours in direct sun while someone at the back needs a lamp. If the architect widens the south window, which seats gain useful daylight hours, and which spend longer in direct sun? Comparing designs calls for **an hour-by-hour map of where daylight falls and how much reaches each part of the room**. A single room average folds those different conditions into one number.

Physical simulation tools such as Radiance can calculate illuminance at each location and time. The cost of generating annual reference data grows as designers move from one room to many, refine the workplane grid and compare alternative windows and obstructions. We study how a model trained on these simulations can predict daylight in a new room. **Our physics-informed AI incorporates how sunlight reaches a location and how light reflects between indoor surfaces.** The aim is to compare more designs with less computation.

## One window, two places to read

Both figures below show Radiance reference results for a 3.00 m × 3.40 m room. We selected two half-metre squares on a horizontal plane at desk height. The squares sit on opposite sides of the window centreline, with both centres 0.75 m from the south wall. The plan marks their positions and the window opening in turquoise. The bars give the mean illuminance of each square at three times on 10 February in a typical meteorological year for Nanjing.

![A and B are mirror-image patches west and east of the window centreline. Morning illuminance is 18,025 lx at A and 1,312 lx at B. In the afternoon it is 1,389 lx at A and 16,694 lx at B.](figures/two_positions.png)

**At 09:30 the western patch, A, receives about 14 times as much light as B. By 15:30 the eastern patch, B, receives about 12 times as much as A.** Midday offers another clue. The room mean reaches **8,502 lx**, yet A and B receive only **1,884 lx** and **2,630 lx**. Where is the brightest part of the room at that hour?

![Three maps of the whole workplane. The bright patch is on the west side in the morning, in front of the south window at midday and on the east side in the afternoon.](figures/workplane.png)

Read the plans with west to the left and east to the right. At midday the brightest region lies directly in front of the south window, between the two sample areas. Each cell shows its mean total illuminance. All three maps use the same logarithmic colour scale.

## How light transport enters the prediction

Consider one workplane cell in the maps. **Direct sunlight** passes through the window and reaches the cell directly. The direction of the sun and the geometry of the opening constrain where that bright patch can fall. **Reflected sunlight** strikes the floor, a wall or another surface before reaching the cell, so sunlight can also contribute outside the direct patch. **Skylight** comes from the visible sky and can reach the cell either through the window alone or after indoor reflections. The three contributions add up to the total illuminance shown in the maps.

The model takes room geometry, sun position and sky conditions as inputs. Geometry guides its direct-sun prediction, the network learns how locations respond to incoming light, and an indoor light-transport calculation accounts for multiple reflections. We evaluate the predictions in rooms held out from training. Alongside total illuminance and the position of sunlit patches, we compare the individual components and the light reaching surfaces such as walls against simulation. A model could underestimate skylight and overestimate reflected sunlight at the same location. The errors would partly cancel in the total but remain visible in the component comparisons.

## Research progress and collaboration

As of December 2026, we have established an annual daylight simulation and prediction workflow using 130 single-storey, south-facing rooms and evaluated it on rooms held out from both training and model selection. In a second study covering a wider range of room configurations, we completed annual simulations and independent spot checks for 568 rooms and compared prediction errors near windows and walls across room types. We are now generating and independently checking annual daylight data for rooms at different floor levels with varying degrees of obstruction from neighbouring buildings.

We welcome collaboration with daylighting, building physics and physics-informed AI researchers, as well as architectural design teams. We are particularly interested in working with measured illuminance from real buildings or design cases with surrounding obstructions to evaluate predictions across locations and sunlight conditions. Please contact Tong Si at [st416@seu.edu.cn](mailto:st416@seu.edu.cn).

## Reproduce the two figures

The sample contains one room at three times, with 672 workplane cells per frame. Each highlighted square spans 16 cells. Its mean illuminance is weighted by the actual area of those cells. [Download the CSV](data/workplane.csv) · [Read about sample selection and quality checks](DATA_CARD.md)

<details>
<summary>Show plotting commands and a value to check</summary>

Run these commands from the preview directory with Python 3.10 or later.

```sh
python -m pip install -r requirements.txt
python scripts/plot_daylight.py
```

The script generates both PNGs from the same CSV. To check the room mean, multiply each cell’s illuminance by its area, sum the products and divide by the total workplane area. At 12:30 the area is **10.20 m²** and the mean is **8,502.04 lx**.

</details>
