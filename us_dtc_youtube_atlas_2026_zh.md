---
title: US DTC YouTube Atlas 2026
date: 2026-06-03
sample_size: 277 channels / 5,695 videos / 4,746 in 16-month window
data_source: YouTube Data API v3
---

# US DTC YouTube Atlas 2026

> 美国 DTC YouTube 生态原创数据研究 — 277 个频道、5,695 个视频、16 个月窗口。

**数据采集日期**: 2026-06-03
**版本**: v1.0
**发布方**: Thunderbit operations research
**姊妹研究**: [US Realtor YouTube Atlas 2026](https://github.com/thunderbit-operations/us-realtor-youtube-atlas-2026)

---

## 我们为什么测这一份

DTC 圈对 YouTube 有两种相互矛盾的印象。一种来自老一代 DTC 教科书:YouTube 是 long-form 高信任度渠道,适合 founder-led 故事和教学内容,Beardbrand、Ezra Firestone 是经典案例。另一种来自 2024 年之后的实操圈反馈:Shorts 抢走了所有流量,DTC 教育内容根本没人看,大家都跑去 LinkedIn 和 X 写帖子了。

两种印象都是基于个人观察,没人系统量化过 — 谁在 DTC YouTube 上真的赢,内容长什么样,头部和长尾的差距有多大。我们用 YouTube Data API v3 抓了 277 个被归类为 DTC operator / educator / 工具公司的频道,每个频道拿最近 30 个上传视频,共 5,695 个视频。再用 15 个规则化关键词桶把视频分类成 case_study、ads_meta、ads_tiktok、email_retention、tools_ai、dropshipping 等等。窗口是 2024-01-01 之后(4,746 个视频),覆盖最近 16 个月。

这一份做完之后,我们对 DTC YouTube 的判断有了几个明确的逆转。**第一名不是任何创作者,是 Shopify 自己的官方账号**,32M 16 个月播放,是第二名 Noah Kagan 的 2.4 倍。**严肃 DTC 内容(CAC、LTV、邮件留存、品牌创意)是流量黑洞**,metrics_finance 桶的视频中位播放只有 52 — 比 AI 工具内容低 37 倍。**反过来,AI 工具类内容是中位播放最高的桶**,超过案例研究、Meta 广告、TikTok 广告。**DTC YouTube 比房产 YouTube 还长尾**:77% 的频道订阅数不到一万,中位频道只有 265 订阅 / 中位视频只有 377 播放。

如果你是 DTC 运营或者考虑用 YouTube 做品牌内容,下面把每一层拆开看。本研究最不舒服的发现可能是:**这 16 个月窗口里 YouTube 上效果最差的恰恰是 DTC 业内公认最严肃、最专业的那部分内容**。如果你之前在做 CAC、LTV、Klaviyo 教程并且 view count 长期在三位数挣扎,数据告诉你的不是"再坚持坚持就好",是"YouTube 算法本身就不奖励这类内容,换平台或换形态"。

---

## DTC YouTube 头部第一名是 Shopify 自己,不是任何创作者

在我们追踪的 277 个频道里,**Shopify 官方账号 16 个月拿了 31,951,830 播放,远超第二名 Noah Kagan 的 13,233,888 — 差距是 2.4 倍**。Shopify 的订阅数只有 480k,在样本里排第 14,但每条视频平均 1,065,061 播放,这个 avg/video 数字是样本第一。

更夸张的是 Top 15 单条视频里 Shopify 占了 **6 席**。位列冠亚军的是同一条视频的两次上传 —《Entrepreneurs: we're built different》,70 秒 Shorts,内容是把 entrepreneurship 包装成身份认同,旁白只有 "we're built different" 这一句。两次上传分别拿了 14.3M 和 9.0M 播放,加起来是这个 16 个月窗口里最高单点播放。其他四席包括 Black Friday 系列(merchants ring opening bell at Nasdaq、Sphere on Las Vegas、Black Friday 上 LED 屏)— 全是品牌叙事,不是工具教学。

|位次 | 频道 | 订阅 | 16 个月播放 | avg/vid |
|---|---|---:|---:|---:|
| 1 | Shopify | 480k | 31.95M | 1.07M |
| 2 | Noah Kagan | 1.18M | 13.23M | 827k |
| 3 | Simon Squibb | 2.37M | 8.67M | 289k |
| 4 | Wholesale Ted | 1.47M | 4.41M | 147k |
| 5 | Greg Isenberg | 644k | 4.36M | 145k |
| 6 | The Startup Show | 4.9k | 2.96M | 99k |
| 7 | Colin and Samir | 1.62M | 2.86M | 95k |
| 8 | Spocket | 97.6k | 2.83M | 118k |
| 9 | Oberlo | 344k | 2.73M | 91k |
| 10 | Marko | 85.1k | 2.41M | 80k |

读这张表的方式不是看名次,是看类型。Top 10 里只有 Wholesale Ted、Greg Isenberg、Marko、Sunny Lenarduzzi 这种偏个体的 educator;**剩下的 6 席要么是平台账号(Shopify)、要么是 founder 个人 IP(Noah Kagan、Simon Squibb、Colin and Samir)、要么是工具公司账号(Spocket、Oberlo)**。"独立 DTC 教育创作者"作为一个 archetype,正在被这几股力量挤压。

对运营团队的含义:如果你的 DTC 品牌想在 YouTube 起量,**最容易被复制的不是 Beardbrand 路线**(2.13M 订阅却只有 1.76M / 16 个月播放,velocity 已经熄火),而是 Shopify 路线 — 把品牌叙事做成 70 秒 Shorts,不教技术。

值得专门拆开看的是 The Startup Show — 这个频道只有 4,910 订阅,但 16 个月拿了 2.96M 播放,avg/vid 是 98,642。在样本里订阅数排第 200 名开外,播放数排第 6。原因是它的内容形式接近 Shopify 路线:60 秒 Shorts 配 founder story,只是讲的是印度创业者(Zomato、Swiggy)。**订阅数完全不是流量预测变量,内容格式才是** — 这点 Shopify 是大号验证,The Startup Show 是小号反向验证。如果你只看订阅数选 benchmark 频道,会错过这种结构性信号。

---

## 硬核运营内容是流量黑洞,身份/财富内容是流量富矿

按内容类型分桶后,有一组数字非常刺眼。

|内容桶 | 视频数 | 中位播放 | 中位时长 |
|---|---:|---:|---:|
| tools_ai | 96 | **1,963** | 194s |
| news_macro | 19 | 1,924 | 75s |
| dropshipping | 148 | 1,799 | 51s |
| ads_meta | 293 | 1,584 | 743s |
| product_sourcing | 133 | 1,544 | 483s |
| case_study | 482 | 1,055 | 848s |
| ads_tiktok | 214 | 881 | 614s |
| founder_vlog | 33 | 748 | 95s |
| interview_pod | 171 | 552 | 888s |
| other | 1,752 | 344 | 57s |
| shopify_setup | 439 | 251 | 272s |
| ads_google | 174 | 193 | 594s |
| branding_creative | 197 | 146 | 138s |
| email_retention | 448 | 142 | 544s |
| amazon_pivot | 41 | 105 | 117s |
| metrics_finance | 106 | **52** | 735s |

最高 metrics_finance 跟最低 tools_ai 的中位播放差 37 倍。这不是数据噪音 — `metrics_finance` 桶有 106 条视频,样本量够。视频内容就是 DTC 圈最严肃的那部分:CAC、LTV、AOV、ROAS、unit economics、contribution margin。这种内容在 LinkedIn 上是高赞高转发的硬通货,**到了 YouTube 中位 52 播放,几乎是被算法直接抹掉了**。

旁边几个紧贴 metrics_finance 的桶也说明同一件事:`branding_creative`(146 播放)、`email_retention`(142 播放)、`amazon_pivot`(105 播放)。这四个桶加起来是 1,033 条视频,占样本的 21.8%,合计只贡献了样本总播放的 3.7% — 投入产出比是负的。

反过来看 Top 15 单条视频里 **11 条被分类成 `other` 桶**。`other` 桶 1,752 条视频,占样本 36.9%,贡献样本总播放的 61.6%。把这 11 个 top 视频的标题列出来:《Entrepreneurs: we're built different》、《The BEST Part of Being Rich》、《Millionaires are Nicer Than you Think》、《Nike HIRED him after this》、《Why Patrick Bet-David Hired Ronaldo's Coach》、《A Billionaire Explains Why Private School is Worth Every Penny》、《How Mark Zuckerburg Became Successful》 — 全是身份、财富、励志、名人。

DTC YouTube 算法奖励的不是"教我怎么做",是"告诉我我可以是谁"。这跟 DTC 圈一直以来的内容假设是反的 — 我们以为长 form 教学是高信任内容,实际数据是身份 / 财富叙事在拿流量,严肃运营内容在被抹掉。

这件事对正在做 email_retention 或 metrics_finance 内容的创作者非常重要,因为投入产出不只是"低",是"负" — 一条 9 分钟的 Klaviyo flow 教程视频在样本里中位 142 播放,意味着花一个工作日做的内容拿不到 200 个观众。如果同样的素材拆成 LinkedIn 帖子,我们在自己的产品分发数据里看到的是 4-15× 的曝光提升。**这不是说严肃内容没有市场,是说市场不在 YouTube 上**。如果你已经在做 metrics_finance 内容并且在 YouTube 上有 6 个月以上的 0-1k 中位播放历史,数据告诉你的是换平台,不是换主题。

---

## AI 工具内容是中位播放最高的桶

样本里只有 96 个视频被分到 `tools_ai` 桶,占视频总数的 2.0%,但中位播放 1,963 — 是所有 15 个桶里最高。

要理解这个数字,得跟两个错觉对照。第一个错觉是"AI 内容已经饱和,大家审美疲劳了"。从样本看不出来 — `tools_ai` 桶的中位播放比 `case_study` 桶高 86%、比 `ads_meta` 桶高 24%、比 `shopify_setup` 桶高 682%。第二个错觉是"AI 工具内容都是 Shorts 流量"。也对一半 — 中位时长 194s(3 分 14 秒),介于 Shorts 和长 form 之间,既不是 60 秒纯 Shorts,也不是 10 分钟教程。

把 `tools_ai` 桶单独拆开看,涵盖的内容主要是 ChatGPT for ecom、AI 自动化(n8n、Zapier)、Claude / Midjourney 在创意环节的应用、AI 工具评测合集。**最佳的视频长度区间是 3-5 分钟单工具评测**,这跟 `dropshipping` 桶的纯 Shorts(51 秒中位时长)是两种不同的形态。

对 DTC 工具公司的含义直接:**做产品 demo + 单工具教程的 3-5 分钟视频,在当前算法下是中位播放最高的内容形式**。Thunderbit 自己作为一个 Chrome 扩展工具,这条数据可以直接复用。

补充一个观察:`tools_ai` 桶的"总播放占比"只有 3.8%,看起来不显眼。但这是因为只有 96 个视频,占样本 2%。换个算法,把每个桶的"中位播放 × 视频数"作为流量势能指标,`tools_ai` 是 1,963 × 96 = 188k 流量势能,跟 `case_study`(1,055 × 482 = 509k)和 `ads_meta`(1,584 × 293 = 464k)在同一个数量级。但 `metrics_finance`(52 × 106 = 5.5k)只有 `tools_ai` 流量势能的 3%。换句话说,只要再多投 2-3 倍的 `tools_ai` 内容,这个桶就会变成流量贡献最大的桶之一,**算法已经给了高 ceiling,缺的是 supply**。

---

## Shorts 和长视频是两条互不接壤的赛道

把 15 个内容桶按中位时长排序,会看到一个干净的双峰分布。

**Shorts 主导区(中位时长 < 2 分钟)**:dropshipping(51s)、other(57s)、news_macro(75s)、founder_vlog(95s)、amazon_pivot(117s)、branding_creative(138s)、tools_ai(194s)。

**长视频区(中位时长 > 5 分钟)**:shopify_setup(272s)、product_sourcing(483s)、email_retention(544s)、ads_google(594s)、ads_tiktok(614s)、metrics_finance(735s)、ads_meta(743s)、case_study(848s)、interview_pod(888s)。

中间几乎没有视频。这意味着 DTC 创作者在选 format 的时候没有真正的"中间长度选项" — 你要么做 Shorts,要么做 10+ 分钟长 form,中间的 4-8 分钟视频要么不存在要么效果不好。这点跟 Realtor Atlas 高度一致(房产 YouTube 也是双峰)。

但 DTC 内容的双峰有一个独特性:**Shorts 区里的桶中位播放高于长视频区**。news_macro 是 75 秒 Shorts,中位播放 1,924;ads_meta 是 12 分钟长视频,中位播放 1,584。同样的题材如果做成 Shorts 比做成长视频更容易破圈。这跟 Realtor Atlas 的结论(长 form home_tour 中位播放高于 Shorts)正好相反 — DTC YouTube 偏向 Shorts,房产 YouTube 偏向长 form。

对内容团队的含义:**如果一个 DTC 题材你只能选一种格式做,默认选 Shorts**。除非这是 case_study / interview / 长教程,有 10+ 分钟的实质内容支撑。中间地带是流量陷阱。

---

## 77% 频道订阅不到一万,中位频道只有 265 订阅

在我们的 277 频道样本里,**206 个频道订阅数低于 10,000**,占 74.4%。剩下的分布是:10k-100k 共 35 个、100k-500k 共 16 个、500k-1M 共 9 个、>1M 共 11 个。中位频道订阅 265,中位视频播放 377。

这跟 Realtor Atlas 形成强烈对比 — 房产 YouTube 的中位频道是 2,030 订阅 / 1,068 播放。DTC YouTube 比房产 YouTube 还小 8 倍,而且更碎。原因有两个:

第一,**DTC 这个词本身比 realtor 更模糊**,任何想做 dropshipping、Shopify side hustle、Amazon FBA 转 Shopify 的人都自称 DTC,导致频道池里有大量小创作者。第二,**DTC YouTube 没有 MLS-listing 这种结构化内容来稳定喂养小频道流量**,realtor 可以靠 home tour 视频起一个小号,DTC 没有等价物 — 你做了 Klaviyo 教程视频,平均播放就是 142,不会有黏性观众。

但这个长尾不是平均分布的 — Top 5 频道(Shopify、Noah Kagan、Simon Squibb、Wholesale Ted、Greg Isenberg)合计拿了 62.6M 播放,**是样本总播放 107.9M 的 58%**。247 个小于 100k 订阅的频道分剩下的 42%。

对中小创作者的含义:**不要把"超过 10k 订阅"当目标,这是 DTC YouTube 长尾的常态,不是过渡阶段**。真正的目标是稳定的 30+ 视频 / 月 cadence 和能反复测试一个内容类型。cadence 章节会进一步拆开这一点。

把这个长尾的几何形状画清楚:中位频道 265 订阅,样本 95 分位数大约在 1.6M 订阅,头部和中位的差距是 6,000 倍。中位视频 377 播放,头部单视频 14.3M 播放,差距是 38,000 倍。**DTC YouTube 是一个比绝大多数 internet 长尾都更陡峭的幂律分布**。Realtor Atlas 里头部与中位频道订阅差距是 ~3,300 倍,DTC YouTube 几乎是它的 2 倍。在这种分布下,平均数(mean)完全没有解释力,中位数才是诚实的指标。任何用"平均 DTC YouTube 频道有 14.9 万订阅 / 19.5 万视频播放"这种 mean-based 数字描述行业的报告,都被头部几个超级账号污染了。

---

## 工具公司账号比创作者账号更能打

在 Top 15 频道里,**Spocket(#8,97.6k 订阅 / 2.83M 16个月播放)和 Oberlo(#9,344k / 2.73M)** 都是 dropshipping 工具公司,不是创作者。Spocket 的 avg/vid 是 117,735,**比 #14 的 Beardbrand(58,706)高 2 倍**,虽然 Beardbrand 订阅数是 Spocket 的 22 倍。

这件事在 Realtor Atlas 里没有等价物 — 房产里没有"工具公司账号也能进 Top 10"这种结构。DTC YouTube 出现这个特征,原因是 dropshipping 这个垂直天然适合工具公司做内容(产品就是工具的 demo),而个体 dropshipping 创作者的内容已经被算法稀释到 1,799 播放的中位。当一个细分赛道的内容形式高度同质化,**做这个工具的公司账号会比做这个工具教程的创作者更有信息优势**,因为公司知道用户实际怎么用、有什么 use case 案例可以拿来做内容。

把范围扩大,Shopify(#1)、Spocket(#8)、Oberlo(#9)这三个工具/平台账号合计贡献了 37.5M 播放,**是样本总播放的 34.7%**。如果再加上 Shopify Education(频道 cadence 第一,300 视频/月)和 Shopify Launch Lab(180 视频/月,Top 4 cadence),Shopify 生态的几个官方账号合起来在样本里基本是一座流量山。

对工具公司 marketing 的含义:**YouTube 是工具公司可以直接打的渠道,不要假设"我们公司账号没人看"**。前提是你的工具有明确的使用场景可以做成 demo 视频,且你愿意保持 50+ 视频 / 月的 cadence。

值得注意的反例是 Chew On This Podcast — 一个专注 DTC 的播客频道,只有 30,500 订阅,但 16 个月拿了 1.94M 播放,avg/vid 64,551。它没有像 Shopify 那样的品牌资产,也不是工具公司,纯靠 interview_pod 形态 + 稳定 30 视频 / 16 个月的节奏。同样的 Honest Ecommerce(42.9 视频/月、采访形态)、DTC Live、DTC Podcast 都在 cadence Top 15 里。**严肃 DTC 内容在播客采访形态下是有市场的,只是不在单人对镜头的教学形态下**。如果工具公司没法做 demo 视频,做 founder 采访系列是退而求其次的可行路线。

---

## Posting cadence 是头部 DTC 教育者的暴力杠杆

把样本按"过去 16 个月每月视频数"排序,前 8 名分别是 Shopify Education(300/月)、Business E-commerce Guides(240/月)、Shopify Launch Lab(180/月)、Arabia Dropshipping(150/月)、Alex Hormozi(128.6/月)、Dan Martell(128.6/月)、Build Your Personal Brand(112.5/月)、DTC Podcast(75/月)。

300/月相当于一天 10 个视频,这是 SEO-自动化-工厂级别的内容产能,不是人能直接生产的产物 — Shopify Education 频道明显是 AI 配音 + 模板生成的批量产线。但更值得注意的是 Hormozi 和 Dan Martell 这种**真人头部 IP 也维持了 128/月**,等于每天 4+ 视频。Realtor Atlas 里最高 cadence 频道是 ~30/月,头部 realtor 维持的是 10-15/月。**DTC 头部教育者的 cadence 是房产头部的 4-13 倍**。

这个差距的原因不复杂 — DTC 内容的边际生产成本低于 home tour。**拍房产视频需要去房子里、租 gimbal、剪 8 分钟成片,DTC 内容可以是创作者在书房对镜头说 3 分钟**。结果就是头部 DTC 教育者可以把 cadence 拉到极致,直接用产能压死中尾部。

样本中位 videos_per_month 是 5.2 — 头部跟中位的差距是 25-58 倍。**如果你是中尾部 DTC 创作者,跟头部拼内容质量是错位竞争,真实的杠杆是 cadence**。这跟一般人对"内容质量为王"的认知是反的,但数据非常明确。

对 DTC operator 的含义:**月发 5 个视频跟月发 30 个视频在 DTC YouTube 算法里不是 6 倍的差距,是数量级的差距**。如果你做不到月发 30+,YouTube 大概率不是你的渠道。

这里有个反直觉的小细节值得提:cadence Top 15 里有几个看起来"小"的频道(Build Your Personal Brand 112.5/月、Honest Ecommerce 42.9/月、Ecommerce Paradise 50/月、DTC Live 50/月),它们的订阅数都在 10k-50k 区间,远不是 Hormozi 那种 IP 规模。但因为 cadence 够,它们的 16 个月累计播放都在 500k-2M 区间。**这说明 cadence 不是头部专属杠杆,中尾部如果能把 cadence 拉起来,实际播放完全够养一个 sales funnel**。Honest Ecommerce 30 视频 16 个月,采访形态,中位订阅级别能拿百万播放,这不是"做不到"的路径,是"愿不愿意做"的路径。

---

## 对三类读者的具体启示

**给单干的 DTC operator,准备起一个 YouTube 频道**:不要做 `metrics_finance` 或 `branding_creative` 内容,中位播放在 52-146 区间,完全是流量黑洞。`tools_ai` 桶中位播放 1,963 是最有 ROI 的入口。如果你有真实 case_study(从 0 做到 $X),做 14 分钟长 form,这是案例桶中位最高的内容类型。除此之外默认选 Shorts。不要期待 10k 订阅以内能赚钱 — 样本里 206 个频道都卡在那个区间,正常状态不是过渡状态。

**给 DTC 工具公司或者 SaaS,包括 Thunderbit 自己**:工具公司账号在 DTC YouTube 是被低估的渠道。Spocket、Oberlo 这种规模的频道一个视频能拿 90k-117k 播放。前提是你做单工具 demo 类的 3-5 分钟视频(`tools_ai` 桶的形态),且保持 50+ 视频 / 月的 cadence。Shopify 路线(品牌叙事 Shorts)是另一条路 — 70 秒身份感视频,投入产出极高,但需要预先有品牌资产支撑。

**给 DTC 内容分发策略**:YouTube 偏向"软" DTC 内容(财富、身份、励志、AI 工具),LinkedIn 偏向"硬" DTC 内容(CAC、LTV、邮件、留存)。**这两个平台几乎是互补关系,不是替代关系** — 同一篇 metrics_finance 内容如果在 YouTube 中位 52 播放,挪到 LinkedIn 可能是 5k 曝光。TikTok 内容(`ads_tiktok` 桶 881 中位播放)是第二梯队的机会,竞争比 Meta 广告内容(`ads_meta` 桶 293 个视频)小一半。

一个具体的分发流程建议:**核心素材一次做**,先用 14 分钟长 form 视频录一遍完整案例(这是 case_study 桶的中位时长),然后由它衍生 3-5 条 60-90 秒 Shorts(news_macro / founder_vlog 桶形态)、1 篇 LinkedIn 长文(metrics_finance / branding_creative 题材)、1 条 TikTok Shorts。这种 one-to-many 的素材复用,在样本里 Top 创作者基本都在用 — Hormozi、Dan Martell、Greg Isenberg 公开提过类似的"content pyramid"打法。**对中小团队,这条流程的关键不是"多平台",是"一次录全,5 个剪辑"**,边际成本远低于每个平台单独制作。

---

## Reproducibility Notes

整套 pipeline 在 YouTube Data API v3 免费配额下可复现,日配额 10,000 units,实际使用 ~1,500 units。

完整流程:

1. 申请 YouTube Data API v3 key,保存到 `~/.youtube_api_key`
2. 运行 `00_build_channel_pool.py` — 解析 40 个 seed handle,扩展 14 个 search query,过滤 country + DTC 关键词 → 277 个频道
3. 运行 `01_fetch_recent_videos.py` — 每个频道最近 30 个视频,共 5,695 个 → `out/videos.csv`
4. 运行 `02_compute_stats.py` — 16 个月窗口聚合 → `out/analysis_stats.json`
5. 运行 `03_make_figs.py` — 5 张图表

详细复现说明、seed 列表、过滤规则、分类正则全部在 GitHub 仓库公开:
**https://github.com/thunderbit-operations/us-dtc-youtube-atlas-2026**

数字稳定性说明:YouTube 播放数每日浮动,结构性结论(频道排名、内容类型中位播放、订阅桶分布)在一个季度内稳定。单视频播放数会持续漂移,Top 15 视频名单在 3 个月内可能换 2-3 个位次。

---

## Methodology & Caveats

**采集日期与样本范围**:本研究数据采集于 2026-06-03,反映 YouTube Data API v3 在该日返回的频道与视频快照。3-6 个月后频道排名、播放数、订阅数都会有显著变化。报告中所有"中位""百分比""倍数"均基于这一时点的截面数据。

**样本来源与样本偏差**:样本由 32 个 resolve 成功的种子 handle 加 14 个搜索关键词扩展构成,过滤条件是 country 字段属于 {US, GB, CA, AU, 空}。这意味着样本天然偏向英语世界的 DTC operator-educator-tool-company 子集,**不代表"全美 DTC 创作者总体"或"全球 DTC 创作者总体"**。具体偏差方向:(a) 偏 educator,因为种子主要选了教 DTC 怎么做的频道,纯品牌官方账号收得较少(Shopify 是个例外,它同时也教学);(b) 偏 dropshipping 子集,因为搜索关键词里包含 "shopify dropshipping" 和 "tiktok shop seller";(c) 偏头部,YouTube `search.list` 接口不会返回订阅数小于 ~500 的频道,真正的 DTC 长尾(零订阅自建小号)在样本之外。读到任何"X% 的 DTC 创作者……"的句子,请理解为"在我们这 277 频道样本里 X%"。

**内容分类方法的局限**:`content_type_guess` 列基于 15 个 regex 桶,在视频标题与描述上做 first-match-wins 匹配。**36.9% 的视频落到 `other` 桶**,这是用透明可复现的 regex 而不是 LLM 分类的代价。`other` 桶进一步细分需要 LLM,但会丧失复现性。本研究优先选择透明性。

**Shorts 与长 form 在 view count 上未做区分**:YouTube 的 `viewCount` 字段不区分 Shorts 和长视频。这影响两类频道的数据解读:Shopify 官方账号的 32M 播放主要由 Shorts 驱动(Top 10 视频里 6 个 Shopify 上传都是 < 70 秒);Wholesale Ted 这种长 form-only 频道的播放数没有 Shorts 红利。报告中提到的"中位播放"是混合数,有放大 Shorts 创作者占比的倾向。

**跨国包含 GB/CA/AU 的取舍**:Davie Fogarty(AU)、Steven Bartlett(GB,通过搜索未直接命中但他的 Diary of a CEO 是 GB)、Ali Abdaal(GB)三位创作者在样本里,主要因为他们的美国 DTC 受众占主导。**严格的 country=US 过滤会让样本损失 ~20% 视频量并失去几个头部频道**,本研究选择包含他们,但建议把 "US" 在本研究语境下理解为"美国市场为主的 DTC YouTube",而非"美国国籍的创作者"。

**16 个月窗口的截断效应**:本研究的窗口是 2024-01-01 之后的视频。在 2024 年之前已经停止更新或大幅减速的频道(例如某些早期 dropshipping 频道)会在样本里显示为 "0 videos in window",被自动剔除出 cadence 和 stats 统计。这导致样本里的 cadence 数字略偏向"目前还活跃的创作者",不是历史的常态。

**样本 echo 效应**:种子中包含 Shopify 官方频道,且 14 个搜索关键词中有 5 个直接包含 "shopify" 或 "dropshipping" — 这些关键词天然把 Shopify-ecosystem 的频道往样本里拉。Shopify-ecosystem 频道在样本里的占比(包括 Shopify 官方、Shopify Education、Shopify Launch Lab、Oberlo、Spocket、Learn With Shopify 等)被这种数据来源放大,**不应解读为 Shopify 在 DTC YouTube 内容份额的市场调研结果**。

---

## 引用

> Thunderbit Research. *US DTC YouTube Atlas 2026 (v1.0).* 2026-06-03.
> https://github.com/thunderbit-operations/us-dtc-youtube-atlas-2026

## 许可

- **代码**(`*.py`)采用 [MIT License](LICENSE)
- **数据**(`out/*.csv`、`out/*.json`)来自 YouTube Data API v3 的公开统计,仅做研究目的的聚合再发布
- **报告正文与图表** 采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/),引用请署名 Thunderbit Research

## 维护者

由 [Thunderbit](https://thunderbit.com) 运营研究团队制作维护。Thunderbit 是一个为非工程师电商 / 营销 / 销售运营人员设计的 AI 数据提取 Chrome 扩展。本研究使用的也是我们对外公开的同一套数据管线方法。

有问题、勘误、或想看下一刀切片的数据?**请在 GitHub 仓库提 issue**。
