---
id: "7660535602802117922"
平台: 抖音
来源: 喜欢
作者: "Lab 305"
类型: 文章
链接: https://www.douyin.com/article/7660535602802117922
发布: 2026-07-09
收录: 2026-12-27
---

# 我用ai给海外商家做网站，月收入达到了六位数 pt.2

## 文案

我用ai给海外商家做网站，月收入达到了六位数   pt.2 \#AI新星计划 \#AI \#工作流 \#Claude \#Codex

## 正文整理

最近一个月，我靠AI给海外的小商户做网站，突破了3万英镑的月收入。

上篇文章本意只是做个分享，提醒大家不要被市面上的AI变现神话骗了，但没想到有80万人看过。荣幸之余决定再分享一些细节。我会通过营销/搭建/交付三个方面进行补充。希望对这个行业感兴趣的朋友能有一点收获。

先回应一下我的基础：艺术从业者，无技术背景，半年前开始通过Cursor接触AI，首个项目是vibecoding出的艺术家社交软件（已上架到海外App Store）。

1.营销

首先我其实不太认可“营销”这个词，也没觉得自己在营销。一旦把自己放在“从别人兜里掏钱”的位置上，心态天然就低了一截。我会把自己做的事定义为帮助小企业主以低成本实现搜索优化，而我只是从win-win局面里拿走应得的劳动报酬。不过还是姑且以“营销”一词代替吧。

检索联系方式：

上一篇为了不跑题把一部分营销渠道省略了，只以邮件举例。真实场景里，没有网站的商家Google 上往往也只留一个座机，而座机加不了 WhatsApp，基本就断了最直接的联系路径。但是GoogleMap有联想功能，百分之六七十的几率能找到店主的fb、ig等账号，这些账号会承载更多联系方式，甚至可以直接对话。除此外还有在政府官网找老板或管理者信息，领英进行检索等。如果你愿意付费的话市面上也有多款找人软件，这一步我只能提供一些简单思路，至于如何开拓自己的市场并没有公式，各位各显神通吧。

冷启动：

我会在开篇先表明我是伦敦艺术大学的一名学生，因为西方人对学生兼职/side project有天然的接受度，同时可以以学术背景作为背书减少信任成本，也解释了为什么我的价格比中介低（资本主义国家不太相信物美价廉那一套）。首条信息尽量精简字数，降低对方阅读成本，给客户留出提问题的空间。

同样以英国餐厅为例，初期可以尝试：“我在xxx旅游时去过你们餐厅，发现打不开你们的网站…”增加回复率以快速验证想法，但任何需要谎言维持的“话术”都非长久之计，这里提供一个我的模版：

发消息前一定调研清楚所在国家/所在行业的作息时间和文化习俗，例如正餐厅尽量避开午/晚高峰，小酒馆要避开次日早晨，开下午茶店的老太太喜欢在起床时看到一句“Morning!”和“Have a nice day :)”。对老派英国人的称呼要用Dear，美国人则会觉得太肉麻了。这个业务接触的是小生意人，他们背后通常不会有一整套严密的系统，所以第一次冷接触经常收不到回复，但这不代表客户没有意愿。我会在第三天/第七天时让agent进行follow-up。

2.搭建
工作流：

个人用的是一套基于Hermes的自研多agent架构，它可以根据agent角色分工的不同，以树状继承制管理Agents的Skills/宪法/权限/MCP接口等等，同时保证各agent拥有独立的记忆和上下文。而Hermes的自我进化功能完美契合这种需要长期运营，不断迭代的项目。

举个例子：X是我的母Agent，也是我个人意志的体现，它承载了一些通用能力如：苏格拉底式追问/RAG索引/信息抓取能力/多Agent调用等。商业Agent作为一级子Agent，会在继承X配置的基础上增加竞品分析/可行性推演等技能，以此类推二级子Agent是我的工作流项目，三级子Agent是工作流中的特定环节如，Agent之间可以实现相互调用，或根据需求派遣等等复杂功能。（比如我的demo制作Agent就是从Design Agent下面的UI/UX子Agent派遣过来的，它可以同时拥有我所需的设计能力和商业能力）

依靠这套架构，我没有使用dify等工作流系统。

自动化：

自动化这个概念听起来实在诱人，但在项目初期它应被设定成目标而不是手段。哪些环节可以被自动化？这是要提前思考的内容，也需要在迭代过程中不断感受，调整。个人评判标准是：可量化/可脚本化/有明确返回标准/AI能力边界内。

想把任务放心地交给AI执行，需要大量返回标准和硬门槛，然而过多限制又会让高级模型发挥不出全部能力，所以大部分搭建时间都是用于寻找这个平衡。

模型选择：
筛选/分析/文案/返回审核：GPT 5.5 High
设计/网页搭建：Opus 4.7 High
生图：Image-2 （让Claude通过bridge调用）
图片识别：Sonnet 5/ Sonnet 4.6 Max
demo部署：Deepseek v4 flash
交付制作：Opus 4.8 High
交付部署/动态接通：GPT 5.5 High

实测下来，一天平均处理十个商家，这个配置刚好可以消耗掉两个5x账号的周额度，如果demo制作替换成Opus 4.8效果会略强，但经常会横跨三个5h额度，导致空闲时间被打断，而且周额度基本卡死，没有留出修改demo和策略飞轮进化的容错空间。

（Agent在自动化流程中可以开多个子agent并行，大幅节省时间的同时成本甚至比单窗口低，因为单窗口每次要跑十多个任务，上下文和压缩成本极重。）

3.交付
部署与维护

部署可以通过Cf大善人免费实现，包括前期demo的托管也一样。我不愿这件事成为主业，业务就得够轻，核心是从一开始就把交付设计成低维护标准。普通的静态网站一次性交付，提供三个月保修期即可；涉及到后台和空位管理可以选择Sanity/Supabase等免费额度高的服务商，并且拿出产品经理的思维，尽量实现傻瓜式操作。前期沟通时我会和商家讲清，超出保修期的维护按小时收费（对现在的AI来说都是小问题），所以维护并非一个值得担心的环节。

我会在交付中提供两次修改机会，为的就是把精力成本控制在三次内（没错大部分都会改到第三次...）

定价

至于收费，我的基础定价是600镑（800刀），会根据需求复杂度调整报价。我的定价其实没什么参考意义，因为所有轻资产AI行业都约等于无本买卖，只要收入能满足心里预期就可以。如果只想赚点小钱，那估计大把非洲东南亚市场等着开辟。

4.

这两天被突如其来的热情裹挟，其中有新手小白也有各行业大佬，大部分时间都用在了解答问题，以至于很难进入学习状态。正如之前视频说过，AI的变化速度是以天计的，稍有懈怠便会错失良机。对于“非网红型创作者”，掉入流量陷阱是致命的，AI领域还有太多方向等我探索，这个号只是用来分享一些相关的知识和见解，但承诺的入门教程一定会做。

就这样，祝好

### 配图：首封邮件模板（餐厅，v2.4）

固定文字、按商家插入的内容、按条件出现的内容分开管理：

> Subject: A quick idea for {Restaurant} / Quick note about {Restaurant}'s website
>
> {greeting_line}
>
> I'm （姓名）, a University of the Arts London student. As a side project, I build websites for local businesses at a much lower cost than a typical agency, without unnecessary website-builder subscriptions or ongoing maintenance fees.
>
> I had a look at how {Restaurant} shows up online. {review_or_local_presence_clause}, but I noticed {specific_issue}.
>
> I made a website preview for {Restaurant}, based on what I thought would suit the place: {demo_url}
>
> （可选，确认对方在用订位平台，且正文不超过 150 词时才加）Quick note: I noticed you use {Platform} for bookings, and I'd keep that working exactly as it does now.
>
> If it looks useful, I'd be happy to talk it through. If this is not relevant, just let me know and I will not contact you again.
>
> Best regards,

- 称呼优先级：Dear Mr/Ms 姓 → Hello 名 → Hello {Restaurant} team → 没有可靠的名字就不发
- 评分 ≥4.3 且评论 ≥50，写 has built a strong local following；否则写 has a clear local presence
- 具体问题六类：链接打不开、手机上难用、慢或没人维护、只有 Facebook 主页、只有平台收录没有网站、用的是第三方页面
- 预览链接：必须能打开、对应的是这家店、检查通过
- 发送：邮箱已验证，且本人批准后才发；没有邮箱或 WhatsApp 的只能手动联系
- 最后检查：105–150 词，不写价格，不编造事实，不保证搜索排名或收入，预览链接可用

### 配图：Agent 结构

母 Agent「X」分两种模式：Architect（高权限）和 Steward（低权限）。下面有 8 个子 Agent：Art&Design、Business-Builder、Coding、Event、FDE、Personal-Assistant、Research-Hub、Trading。图中母 Agent 使用 deepseek-v4-pro。
