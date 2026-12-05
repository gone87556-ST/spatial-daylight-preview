# 南京住宅房间建模依据

[English](MODELLING_REFERENCES.md) · [项目首页](../README.zh-CN.md)

以下文件用于构造南京住宅采光研究的合成场景。规范帮助筛选房间净尺寸和窗洞，规划文件帮助筛选可能的楼间布置。保留哪些平面、层高档位和邻楼错位组合，由研究设计决定。核对日期为 2026 年 12 月 5 日。

| 构造要素 | 文件与官方来源 | 在研究中怎样使用 |
| --- | --- | --- |
| 住宅空间与临空窗 | [GB 55038—2025《住宅项目规范》][housing] | 按房间用途核对空间尺度及层高、净高要求。低窗台场景另核临空条件和防护要求。 |
| 江苏住宅房间与采光窗 | [DB32/3920—2020《住宅设计标准》][jiangsu-housing] | 按适用条件核对卧室、起居室、厨房等房间的净尺寸与采光窗地面积比。窗地面积比用于几何初筛，照度由仿真计算。 |
| 建筑天然采光 | [GB 55016—2021《建筑环境通用规范》][environment] | 核对天然采光的评价要求。首页 CSV 记录的是南京典型气象年中三个时刻的工作面照度。 |
| 窗洞尺寸 | [GB/T 5824—2021《建筑门窗洞口尺寸系列》][openings] | 以推荐的洞口标志尺寸系列对照候选窗宽、窗高。模型分别记录洞口和净玻璃面积。 |
| 标准化外窗 | [DB32/4418—2022《居住建筑标准化外窗系统应用技术规程》][windows] | 对照表 1 及其表注核查单樘标准化外窗的规格与适用条件。 |
| 落地玻璃的使用安全 | [GB 55031—2022《民用建筑通用规范》][civil] | 依据第 6.5.5 条核对落地窗安全玻璃和防撞提示的适用条件；住宅临空窗的防坠要求另见《住宅项目规范》。 |

**工况 3 的楼间距另有规划依据。** [《江苏省城市规划管理技术规定》（2025 年版）][spacing]用于核对平行布置的间距条件；[《南京市建设工程规划设计方案审查办法》][nanjing]用于核对本地的间距起算和适用系数。几何初筛用于选择仿真场景，标准日日照时数须另行计算。[南京市 2026 年修订决定][nanjing-update]

这些公开记录给出研究模型的几何条件；工程项目的整体合规性还需结合具体地块、完整户型和构造做专项核验。采用旧版条文前需对照上列主管部门公告中的废止清单。[查看代表场景](SCENARIOS.zh-CN.md) · [返回项目首页](../README.zh-CN.md)

[housing]: https://www.mohurd.gov.cn/gongkai/zc/wjk/art/2025/art_66adac27fa2144bb86f98fe4c297efd6.html
[jiangsu-housing]: https://std.samr.gov.cn/db/search/stdDBDetailed?id=B96682D1F0F92591E05397BE0A0A48B6
[environment]: https://www.beijing.gov.cn/zhengce/zhengcefagui/qtwj/202204/t20220412_2674315.html
[openings]: https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=A54737A4122F4F4414488FA481337334
[windows]: https://dbba.sacinfo.org.cn/portal/online/73540bc1b367c8f408a9da5cb149da967bed336db3e3baf64de6a6b91ce1f22f
[civil]: https://www.mohurd.gov.cn/gongkai/zc/wjk/art/2022/art_17339_767703.html
[spacing]: https://zrzy.jiangsu.gov.cn/gtxxgkfile/1774930037191.pdf
[nanjing]: https://ghj.nanjing.gov.cn/njsgtzyj/202607/t20260710_5875027.html
[nanjing-update]: https://ghj.nanjing.gov.cn/njsgtzyj/202607/t20260710_5874979.html
