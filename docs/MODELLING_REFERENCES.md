# Sources for the Nanjing room models

[中文](MODELLING_REFERENCES.zh-CN.md) · [Project overview](../README.md)

These sources informed the synthetic Nanjing residential scenes. Building standards guided the choice of room dimensions and openings. Planning documents informed the layout of neighbouring buildings. The project team selected the individual plans, storey heights and offsets to compare. References checked on 5 December 2026.

| Model input | Official source | How it informed the model |
| --- | --- | --- |
| Residential space and low windows | [GB 55038–2025][housing] | Screen room dimensions, floor-to-floor heights and clear heights by room use. Consider the drop beyond a low window when checking the need for a guard. |
| Room dimensions and daylight openings in Jiangsu | [DB32/3920–2020][jiangsu-housing] | Check applicable dimensional requirements for bedrooms, living rooms and kitchens. Screen openings by window-to-floor area ratio, then calculate illuminance through simulation. |
| Daylight in buildings | [GB 55016–2021][environment] | Identify the applicable daylight assessment requirements. The public CSV reports workplane illuminance at three times in a typical meteorological year for Nanjing. |
| Window openings | [GB/T 5824–2021][openings] | Compare candidate opening widths and heights with the recommended nominal sizes. Model records distinguish the opening area from the clear glazed area. |
| Standardised exterior windows in Jiangsu | [DB32/4418–2022][windows] | Use Table 1 and its notes to check the dimensions and conditions for individual standardised window units. |
| Safety of floor-to-ceiling glazing | [GB 55031–2022][civil] | Check when safety glazing and collision markings apply to floor-to-ceiling windows under clause 6.5.5. The residential code separately addresses guarding at low windows above a drop. |

**Building spacing in Setting 3.** The [2025 Jiangsu urban planning provisions][spacing] informed the spacing of parallel buildings. [Nanjing's planning review measures][nanjing] informed where to measure the gap and which local coefficients apply. The spacing screen selects geometries for simulation. Sunlight duration on the prescribed assessment day requires a separate calculation. [Nanjing's 2026 revision notice][nanjing-update]

The examples document research geometry. Project-level compliance requires a review of the actual site, complete dwelling layout and construction details. The publication notices above identify superseded clauses in earlier standards. [Representative scenes](SCENARIOS.md) · [Project overview](../README.md)

[housing]: https://www.mohurd.gov.cn/gongkai/zc/wjk/art/2025/art_66adac27fa2144bb86f98fe4c297efd6.html
[jiangsu-housing]: https://std.samr.gov.cn/db/search/stdDBDetailed?id=B96682D1F0F92591E05397BE0A0A48B6
[environment]: https://www.beijing.gov.cn/zhengce/zhengcefagui/qtwj/202204/t20220412_2674315.html
[openings]: https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=A54737A4122F4F4414488FA481337334
[windows]: https://dbba.sacinfo.org.cn/portal/online/73540bc1b367c8f408a9da5cb149da967bed336db3e3baf64de6a6b91ce1f22f
[civil]: https://www.mohurd.gov.cn/gongkai/zc/wjk/art/2022/art_17339_767703.html
[spacing]: https://zrzy.jiangsu.gov.cn/gtxxgkfile/1774930037191.pdf
[nanjing]: https://ghj.nanjing.gov.cn/njsgtzyj/202607/t20260710_5875027.html
[nanjing-update]: https://ghj.nanjing.gov.cn/njsgtzyj/202607/t20260710_5874979.html
