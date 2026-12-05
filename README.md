<h1 align="center">
  <img src="figures/daylight-icon.png" alt="A south-facing window and its sunlit patch" width="56" height="56"><br>
  Predicting annual daylight in residential rooms with physics-informed AI
</h1>

<p align="center">
  <a href="README.zh-CN.md">中文</a> ·
  <a href="#one-south-facing-window-two-workplane-patches">Maps</a> ·
  <a href="#research-progress-and-collaboration">Progress</a> ·
  <a href="data/workplane.csv">Sample CSV</a> ·
  <a href="TEAM.md">Team</a>
</p>

Imagine two south-facing bedrooms with the same floor plan and window, facing the same neighbouring building from different floors. At which hours of the year does that building block sunlight in each room? Does the difference in daylight stay near the window or reach the back of the room? Answering these questions calls for **an hour-by-hour map of how much daylight reaches each part of the room**.

Our starting point is a set of parametric bedroom prototypes built in Rhino for our study of housing in Nanjing. We use typical meteorological year data for Nanjing and Radiance to calculate hourly reference illuminance across the workplane. As the number of layouts, windows and obstructions grows, detailed annual simulations become more costly. We study how incorporating light transport into AI can speed up annual daylight prediction for new residential spaces.

## One south-facing window, two workplane patches

In Scenario 1, no neighbouring building shades the window, yet the sunlit patch moves across the same bedroom over the day. Scenario 3 then compares the same room layout on different floors when a neighbouring building casts shade.

**Radiance reference simulation** · 10 February in the Nanjing typical meteorological year · 3.00 m × 3.40 m bedroom prototype

![Total workplane illuminance at 09:30, 12:30 and 15:30. The bright patch moves from the west side to the area in front of the south window, then to the east.](figures/workplane.png)

*West is on the left and east on the right. The turquoise line marks the south window. Each cell shows mean total illuminance, with a common logarithmic colour scale across the three times.* [Download the share image](figures/social-preview.png)

What would you see if you stayed in one place? We selected two half-metre squares at desk height, A in the west and B in the east. They sit on opposite sides of the window centreline, with both centres 0.75 m from the south wall. The plan marks their locations and the bars compare their mean illuminance.

![The western patch A and eastern patch B are symmetric about the window centreline. At 09:30 they receive 18,025 and 1,312 lx, respectively. At 15:30 they receive 1,389 and 16,694 lx.](figures/two_positions.png)

> **The west side is brighter in the morning and the east side in the afternoon.** At 09:30, A receives about **14 times** as much light as B. By 15:30, B receives about **12 times** as much as A. At midday the room mean reaches **8,502 lx**. The brightest patch falls between A and B. Their respective means are **1,884 lx** and **2,630 lx**.

## How light transport enters the prediction

Sunlight entering the window can reach the workplane directly or strike a wall or the floor and reflect onto another part of the room. Light from the sky can also reach the workplane directly through the window or after indoor reflection. **Direct sunlight, reflected sunlight and skylight** add up to the total illuminance at each location.

We incorporate room and window geometry, sun position and indoor reflections into the predictions and compare them with Radiance reference results in rooms held out from training. Comparing the components helps explain local errors. For example, underestimating skylight and overestimating reflected sunlight at the same location can produce errors that partly cancel in the total.

## Research progress and collaboration

| Scenario | Study setting | Research question | Progress (December 2026) |
| --- | --- | --- | --- |
| [Scenario 1](docs/scenarios/01-south-bedroom.md) | **Single-storey bedrooms** | How do room width, depth and south-window size affect daylight? | We established the annual simulation and prediction workflow on 130 models and evaluated it on rooms held out from training and model selection. |
| [Scenario 2](docs/scenarios/02-storey-height.md) | **Floor plans and storey heights** | How does daylight change when the plan stays fixed and the storey height varies? | The 142 floor-plan families at four heights give 568 combinations, including the original 130 models. Annual simulations and independent spot checks are complete. |
| [Scenario 3](docs/scenarios/03-floors-and-neighbours.md) | **Floor level and neighbours** | How do an open view, an opposite building and an offset building affect the same room type across floors? | Building geometry is complete. This stage covers annual simulation and independent spot checks. |
| [Scenario 4](docs/scenarios/04-room-and-window-types.md) | **Other residential spaces** | How do orientation, floor plan, window type and features next to the window affect daylight in spaces such as living rooms and kitchens? | Representative scenes have been modelled and their geometry checked. |

[Sources for room dimensions, window openings and building spacing](docs/MODELLING_REFERENCES.md)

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

## Research team and institutions

[Professor Qiao Wang’s group at Southeast University](TEAM.md) · Data Science and Data Engineering Laboratory · [Jiangsu Engineering Research Center for Intelligent Urban Design Science](https://www.seu.edu.cn/28454/list.htm)

<p>
  <a href="https://www.seu.edu.cn/2023/0527/c47321a446813/page.htm"><img src="figures/affiliations/southeast-university.png" width="80" height="80" alt="Southeast University emblem"></a>
  &nbsp;&nbsp;
  <a href="https://radio.seu.edu.cn/2020/0403/c1588a322951/page.htm"><img src="figures/affiliations/school-of-information.png" width="80" height="80" alt="School of Information Science and Engineering emblem"></a>
</p>

[Southeast University emblem](https://www.seu.edu.cn/2023/0527/c47321a446813/page.htm) · [School of Information Science and Engineering emblem](https://radio.seu.edu.cn/2020/0403/c1588a322951/page.htm)
