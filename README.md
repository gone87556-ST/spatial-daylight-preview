# Predicting annual daylight in residential rooms with physics-informed AI

[中文](README.zh-CN.md) · [Sample data](data/workplane.csv) · [Data card](DATA_CARD.md) · [Research team](TEAM.md#english)

Imagine two south-facing bedrooms with the same floor plan and window, facing the same neighbouring building from different floors. At which hours of the year does that building block sunlight in each room? Does the difference in daylight stay near the window or reach the back of the room? Answering these questions calls for **an hour-by-hour map of how much daylight reaches each part of the room**.

Our starting point is a set of parametric bedroom prototypes built in Rhino for our study of housing in Nanjing. We use typical meteorological year data for Nanjing and Radiance to calculate hourly reference illuminance across the workplane. As the number of layouts, windows and obstructions grows, detailed annual simulations become more costly. We study how incorporating light transport into AI can speed up annual daylight prediction for new residential spaces.

## One south-facing window, two workplane patches

**Radiance reference simulation · One room · Three times**

Start with a 3.00 m × 3.40 m bedroom prototype. We selected two half-metre squares on a horizontal plane at desk height. They sit on opposite sides of the window centreline, with both centres 0.75 m from the south wall. The plan marks their positions and shows the window opening in turquoise. The bars give the mean illuminance of each square at three times on 10 February in the Nanjing weather year.

![The western patch A and eastern patch B are symmetric about the window centreline. At 09:30 they receive 18,025 and 1,312 lx, respectively. At 15:30 they receive 1,389 and 16,694 lx.](figures/two_positions.png)

**At 09:30 the western patch, A, receives about 14 times as much light as B. By 15:30 the eastern patch, B, receives about 12 times as much as A.** At midday the room mean reaches **8,502 lx**, yet A and B receive only **1,884 lx** and **2,630 lx**. Where is the brightest part of the room at that hour?

![Three maps of total workplane illuminance. The bright patch is on the west side in the morning, in front of the south window at midday and on the east side in the afternoon.](figures/workplane.png)

West is on the left and east on the right. At midday the brightest region lies directly in front of the south window, between the two sample patches. Each cell shows its mean total illuminance. All three maps use the same logarithmic colour scale. [Download the share image](figures/social-preview.png)

## How light transport enters the prediction

Sunlight entering the window can reach the workplane directly or strike a wall or the floor and reflect onto another part of the room. Light from the sky can also reach the workplane directly through the window or after indoor reflection. **Direct sunlight, reflected sunlight and skylight** add up to the total illuminance at each location.

We incorporate room and window geometry, sun position and indoor reflections into the predictions and compare them with Radiance reference results in rooms held out from training. Comparing the components helps explain local errors. For example, underestimating skylight and overestimating reflected sunlight at the same location can produce errors that partly cancel in the total.

## Research progress and collaboration

As of December 2026, the study covers the following stages.

| Stage | Research question and progress |
| --- | --- |
| Single-storey, south-facing bedrooms | How do room width, depth and window size affect daylight? We established the annual simulation and prediction workflow using 130 room models and evaluated predictions in rooms held out from training and model selection. |
| Floor plans and storey heights | How does daylight change when a floor plan is kept fixed and the storey height varies? The study covers 142 floor-plan families at four heights each, giving 568 combinations including the original 130 models. Annual simulations and independent spot checks are complete. |
| Floor level and neighbouring buildings | How does daylight vary across floors with an open view, a building directly opposite or one offset to the side? Building geometry is complete. This stage is in annual simulation and independent spot checking. |
| Future work | Extend the study to other residential spaces and examine the effects of different floor plans and window types. |

We welcome enquiries from anyone interested in collaborating on this project. Please contact Tong Si at [st416@seu.edu.cn](mailto:st416@seu.edu.cn).

## Reproduce the two figures

The sample comes from one room in the training set, with 672 workplane cells at each time. Each highlighted square spans 16 cells. Its mean illuminance is weighted by cell area. You can redraw the maps, compare the two patches and recalculate the room means. The source room passed independent spot checks at three other times. For the three frames shown here, we checked the exported data and room means. [Download the CSV](data/workplane.csv) · [Read the data card](DATA_CARD.md)

<details>
<summary>Show plotting commands and a value to check</summary>

Run these commands from the preview directory with Python 3.10 or later.

```sh
python -m pip install -r requirements.txt
python scripts/plot_daylight.py
```

The script generates both figures and a wide-format share image from the same CSV. To check the room mean, multiply each cell’s illuminance by its area, sum the products and divide by the total workplane area. At 12:30 the area is **10.20 m²** and the mean is **8,502.04 lx**.

</details>
