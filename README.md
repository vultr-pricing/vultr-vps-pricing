# Vultr VPS价格表：全部云服务器每月、每小时价格和抓取脚本

**Vultr价格从每月 $5 起：常用的普通型 1 核 1 GB 每月 $5，按小时计费，一个月最多算 672 小时，开半个月只付半个月左右；关机照样扣费，删除才停。** 下面的价格来自 Vultr 公开的方案接口（2026 年 12 月抓取），全部 158 款方案的每月、每小时价格就在这个仓库的 `data/` 文件夹里，附一个抓取脚本，随时能跑一次拿到最新价格，用法见[价格数据和抓取脚本](#价格数据和抓取脚本)。想先开一台试试，[注册 Vultr，开一台每月 $5 的普通型](https://www.vultr.com/?ref=8985760)，用完删除就停止计费。

**目录**：[**Vultr VPS价格推荐**](#vultr-vps价格推荐三款常用方案) · [各类型起步价](#vultr-vps多少钱一个月各类型的起步价) · [价格数据和脚本](#价格数据和抓取脚本) · [按小时怎么算](#vultr计费按小时怎么算) · [关机扣不扣费](#关机扣不扣费关机照样扣删除才停) · [额外收费](#除了服务器还有哪些收费) · [付款和赠金](#付款方式和新用户赠金) · [怎么花得少](#怎么花得少五个省钱的办法) · [常见问题](#常见问题)

## Vultr VPS价格推荐：三款常用方案

**Vultr VPS价格推荐先看普通型（Regular）：1 核 1 GB 每月 $5，1 核 2 GB 每月 $10，2 核 4 GB 每月 $20，都按小时计费。** 下面三款在东京、首尔、硅谷、洛杉矶这些离大陆近的机房都能开：

> [!TIP]
> **拿不准就选性价比优先的 1 核 2 GB：每月 $10，2 GB 内存装宝塔、跑 WordPress 够用。** 只是练手、测线路，选价格优先的 1 核 1 GB；要放好几个网站或者跑数据库，选配置优先的 2 核 4 GB，[领 $300 试用赠金注册](https://www.vultr.com/?ref=9644905-9J)，新账号 30 天内有效，先用赠金试一个月。

<!-- 推荐方案三款表：由 businesses/vultr/github/cards.py 生成，改内容改 cards.json -->
<table>
<thead>
<tr><th width="400" align="center">价格优先</th><th width="400" align="center">⭐ 性价比优先 · 推荐</th><th width="400" align="center">配置优先</th></tr>
</thead>
<tbody>
<tr><td align="center">普通型 1 核 1 GB</td><td align="center"><b>普通型 1 核 2 GB</b></td><td align="center">普通型 2 核 4 GB</td></tr>
<tr><td align="center">$5&nbsp;/&nbsp;月</td><td align="center"><b>$10&nbsp;/&nbsp;月</b></td><td align="center">$20&nbsp;/&nbsp;月</td></tr>
<tr><td align="center">1 GB 内存 · 25 GB SSD</td><td align="center"><b>2 GB 内存 · 55 GB SSD</b></td><td align="center">4 GB 内存 · 80 GB SSD</td></tr>
<tr><td align="center">每月 1 TB 流量</td><td align="center"><b>每月 2 TB 流量</b></td><td align="center">每月 3 TB 流量</td></tr>
<tr><td align="center">练手、测线路够用</td><td align="center"><b>装宝塔、WordPress 够用</b></td><td align="center">多个网站、跑数据库</td></tr>
<tr><td align="center"><a href="https://www.vultr.com/?ref=8985760">注册开通</a></td><td align="center"><b><a href="https://www.vultr.com/?ref=8985760">👉 注册开通</a></b></td><td align="center"><a href="https://www.vultr.com/?ref=9644905-9J">领 $300 赠金开通</a></td></tr>
</tbody>
</table>

价格以 Vultr 购买页为准；同一款开在圣保罗贵 50%，例如 1 核 1 GB 是每月 $7.5。配置不够随时能在控制台里升级，只能往上升，不能降回小的。

## Vultr VPS多少钱一个月：各类型的起步价

**多数人用普通型就够：同样 1 核 1 GB，普通型每月 $5，高频型、高性能型每月 $6；独享 CPU 的优化型每月 $28 起。**

<table>
<thead>
<tr><th width="300" align="left">类型</th><th width="400" align="left">特点</th><th width="316" align="center">最便宜一款</th></tr>
</thead>
<tbody>
<tr><td align="left">普通型（Regular）</td><td align="left">共享 CPU、普通 SSD</td><td align="center">1 核 1 GB，每月 $5</td></tr>
<tr><td align="left">高频型（High Frequency）</td><td align="left">3GHz 以上 Intel CPU、NVMe 硬盘</td><td align="center">1 核 1 GB，每月 $6</td></tr>
<tr><td align="left">高性能型（High Performance）</td><td align="left">新一代 CPU、NVMe，流量更多</td><td align="center">1 核 1 GB，每月 $6</td></tr>
<tr><td align="left">优化型（Optimized）</td><td align="left">独享 CPU</td><td align="center">1 核 2 GB，每月 $28</td></tr>
<tr><td align="left">VX1</td><td align="left">新的一类，系统盘用块存储</td><td align="center">2 核 4 GB，每月 $29.2</td></tr>
<tr><td align="left">GPU</td><td align="left">按显卡型号计价</td><td align="center">A16 6 核，每月 $344</td></tr>
</tbody>
</table>

表里是每月的封顶价，每小时价格在仓库的数据文件里。同一类型里配置往上翻倍，价格也大致翻倍：普通型 1 核 2 GB 每月 $10，2 核 4 GB 每月 $20，4 核 8 GB 每月 $40。全部 158 款见下一节的价格数据。

## 价格数据和抓取脚本

**`data/vultr-plans-2026-12.csv` 是 2026 年 12 月从 Vultr 公开方案接口抓的全部 158 款方案；`fetch_prices.py` 一条命令就能拿到最新的。**

```bash
git clone https://github.com/vultr-pricing/vultr-vps-pricing.git
cd vultr-vps-pricing
python3 fetch_prices.py
```

- 只用 Python 自带的库，不需要 Vultr 账号和 API 密钥，这个接口是公开的。
- 运行后把全部方案存成 `data/vultr-plans-<年-月>.csv`，并列出每种类型最便宜的 3 款。
- `python3 fetch_prices.py -t vc2` 只看普通型（类型：vc2 普通型、vhf 高频型、vhp 高性能型、voc 优化型、vx1）；`-n 10` 每种类型列 10 款。

CSV 每一行是一款方案，各列：方案ID、类型、vCPU、内存GB、硬盘GB、每月流量TB、每月美元、每小时美元、每月封顶小时、可开机房数、圣保罗每月美元（只有圣保罗加价，其他机房同价，这一列空着就是不加价）。可开机房数是 0 的方案，接口里列着但现在哪个机房都开不了。

<details>
<summary>运行结果（2026 年 12 月，每种类型最便宜的 3 款）</summary>

```text
== 普通型
  vc2-1c-0.5gb-v6            1 核   0.5 GB 内存    10 GB 硬盘  每月 $2.5      每小时 $0.003   2 个机房
  vc2-1c-0.5gb               1 核   0.5 GB 内存    10 GB 硬盘  每月 $3.5      每小时 $0.005   1 个机房
  vc2-1c-1gb                 1 核   1.0 GB 内存    25 GB 硬盘  每月 $5        每小时 $0.007  30 个机房

== 高频型
  vhf-1c-1gb                 1 核   1.0 GB 内存    32 GB 硬盘  每月 $6        每小时 $0.008  30 个机房
  vhf-1c-2gb                 1 核   2.0 GB 内存    64 GB 硬盘  每月 $12       每小时 $0.016  31 个机房
  vhf-2c-2gb                 2 核   2.0 GB 内存    80 GB 硬盘  每月 $18       每小时 $0.025  31 个机房

== 高性能型
  vhp-1c-1gb-amd             1 核   1.0 GB 内存    25 GB 硬盘  每月 $6        每小时 $0.008  30 个机房
  vhp-1c-1gb-intel           1 核   1.0 GB 内存    25 GB 硬盘  每月 $6        每小时 $0.008  31 个机房
  vhp-1c-2gb-amd             1 核   2.0 GB 内存    50 GB 硬盘  每月 $12       每小时 $0.016  31 个机房

== 优化型（独享 CPU）
  voc-c-1c-2gb-25s-amd       1 核   2.0 GB 内存    25 GB 硬盘  每月 $28       每小时 $0.038  36 个机房
  voc-g-1c-4gb-30s-amd       1 核   4.0 GB 内存    30 GB 硬盘  每月 $30       每小时 $0.041  36 个机房
  voc-m-1c-8gb-50s-amd       1 核   8.0 GB 内存    50 GB 硬盘  每月 $40       每小时 $0.055  36 个机房

== VX1
  vx1-c-2c-4g                2 核   4.0 GB 内存     1 GB 硬盘  每月 $29.2     每小时 $0.04    9 个机房
  vx1-c-2c-4g-120s           2 核   4.0 GB 内存   120 GB 硬盘  每月 $41.2     每小时 $0.056  12 个机房
  vx1-g-2c-8g                2 核   8.0 GB 内存     1 GB 硬盘  每月 $43.8     每小时 $0.06    9 个机房

== GPU
  vcg-a16-6c-60g-16vram      6 核  60.0 GB 内存   350 GB 硬盘  每月 $344      每小时 $0.471   9 个机房
  vcg-a16-12c-120g-32vram    12 核 120.0 GB 内存   700 GB 硬盘  每月 $688      每小时 $0.942   8 个机房
  vcg-l40s-16c-180g-48vram   16 核 180.0 GB 内存  1200 GB 硬盘  每月 $1203.12  每小时 $1.671   0 个机房
```

</details>

数据按 CC BY 4.0 授权，转载注明出处即可；脚本随意使用和修改，见 `LICENSE`。

## Vultr计费：按小时怎么算

**Vultr 按小时计费，不满 1 小时按 1 小时算；普通型、高频型、高性能型、优化型每月最多算 672 小时，满了就不再加钱，所以“每月 $10”就是一个月的封顶价。** GPU 和 VX1 按每月 730 小时算。

<img src="images/hourly-billing.svg" alt="Vultr 按小时计费：1 核 2 GB 每月 10 美元，开 1 天约 0.36 美元，10 天约 3.57 美元，满 672 小时封顶 10 美元" width="100%">

*图：开得越久付得越多，满 672 小时（28 天）以后封顶。*

<table>
<thead>
<tr><th width="340" align="left">开多久</th><th width="338" align="center">1 核 1 GB（每月 $5）</th><th width="338" align="center">1 核 2 GB（每月 $10）</th></tr>
</thead>
<tbody>
<tr><td align="left">1 小时</td><td align="center">不到 1 美分</td><td align="center">约 1.5 美分</td></tr>
<tr><td align="left">1 天</td><td align="center">约 $0.18</td><td align="center">约 $0.36</td></tr>
<tr><td align="left">10 天</td><td align="center">约 $1.79</td><td align="center">约 $3.57</td></tr>
<tr><td align="left">满 28 天（672 小时）以后</td><td align="center">$5 封顶</td><td align="center">$10 封顶</td></tr>
</tbody>
</table>

表里按“月费 ÷ 672 × 开机小时数”估算；购买页上的每小时价格只显示三位小数（例如 $0.014），实际以账单为准。

- **月中开、月中删，只付开着的那些小时。** 每月月初出一次账单，结算上个月的费用。
- **钱从账户余额或绑定的卡里扣。** 用支付宝的是先充值，费用从余额里扣；余额用完以后费用还在继续算。

## 关机扣不扣费：关机照样扣，删除才停

**关机（Stop）不停止计费，删除（Destroy）才停。** 关机以后 CPU、内存、硬盘和 IP 还给你留着，所以照常按小时收费，一台每月 $10 的服务器关机放一个月，照样是 $10。

- **想留数据又不想一直付服务器的钱**：先做快照，再删除服务器；以后用快照新开一台。快照本身也收费，见下一节。
- **删除以后数据就没了**，Vultr 不会替你保留。
- **余额用完或者卡扣不出来会欠费**，一直不处理会被暂停服务，后果和补缴办法见 [Vultr 欠费会怎样](https://www.vultr-cn.com/qianfei/?f=gh-price)。

## 除了服务器，还有哪些收费

**常见的额外收费有六项，大多数人只会碰到快照和保留 IP。**

<img src="images/extra-charges.svg" alt="Vultr 额外收费：快照每 GB 每月 0.05 美元，自动备份是服务器月费的 20% 到 30%，保留 IP 约每月 3 美元，流量超出每 GB 0.01 美元，Windows 每个 vCPU 每月 16 美元，圣保罗机房贵 50%" width="100%">

<table>
<thead>
<tr><th width="250" align="left">项目</th><th width="380" align="left">怎么收</th><th width="386" align="left">说明</th></tr>
</thead>
<tbody>
<tr><td align="left">快照</td><td align="left">每 GB 每月 $0.05</td><td align="left">按快照大小算，不用的删掉</td></tr>
<tr><td align="left">自动备份</td><td align="left">服务器月费的 20%（每周）或 30%（每天）</td><td align="left">开机时按需要勾选</td></tr>
<tr><td align="left">保留 IP（Reserved IP）</td><td align="left">每小时 $0.004，约每月 $3</td><td align="left">不挂在服务器上也收费</td></tr>
<tr><td align="left">流量超出</td><td align="left">每 GB $0.01</td><td align="left">账号每月先送 2 TB，再加每台服务器自带的额度</td></tr>
<tr><td align="left">Windows 授权</td><td align="left">每个 vCPU 每月 $16</td><td align="left">Linux 系统没有这笔</td></tr>
<tr><td align="left">圣保罗机房</td><td align="left">同一款贵 50%</td><td align="left">其他机房同价</td></tr>
</tbody>
</table>

每月流量够不够用、超了怎么算，见 [Vultr 流量怎么算](https://www.vultr-cn.com/liuliang/?f=gh-price)。

## 付款方式和新用户赠金

**Vultr 支持支付宝、信用卡（银联卡也在这一栏）、PayPal 和加密货币，没有微信支付；充进去的钱不退款。** 支付宝是先充值再用；信用卡可以只绑卡、先不充钱。

新账号有最高 $300 试用赠金：要绑定信用卡或 PayPal 才到账，30 天内有效，开机按正常价格从赠金里扣；30 天后没用完的作废，还开着的服务器从那时起按小时收费。打算长期开配置高一点的服务器，用[开头方案表](#vultr-vps价格推荐三款常用方案)里“领 $300 赠金开通”那个按钮注册，先把几种配置试一个月，合适再付费。

## 怎么花得少：五个省钱的办法

**省钱就三件事：不用就删、从小配置开始、别让快照和保留 IP 白白挂着。**

1. **不用的服务器删除，不要关机。** 关机照样计费。
2. **先开小配置，不够再升级。** 升级随时能做，但只能往上升。
3. **选机房时避开圣保罗。** 同一款贵 50%，其他机房同价。
4. **月底看一眼账单页的本月费用。** 快照、保留 IP、自动备份这些容易忘，一起清理。
5. **新账号先用赠金试。** 几个机房、几种配置都开一台对比，30 天内选定再付费。

## 常见问题

### Vultr 最便宜的套餐多少钱？

**接口里最便宜的是每月 $2.5 的 1 核 512 MB，但它只有 IPv6，只在 2 个机房能开；$3.5 那款只在 1 个机房。** 多数机房能开的最便宜一款是每月 $5 的 1 核 1 GB。

### Vultr 有免费服务器吗？

**有一个免费计划（Free Tier），但要申请，名额有限。** 配置是 1 核 512 MB、10 GB SSD，只在迈阿密、西雅图、法兰克福三个机房；Vultr 按申请时填的信息打分，再随机发放资格。

### Vultr 是按月付还是按小时付？

**按小时计费，每月月初出一次账单。** 月中开、月中删，只付开着的那些小时。

### 开了服务器没怎么用，也收费吗？

**收费。** 从开机那一刻起按小时算，不管用不用、开不开机，删除才停。

### Vultr 价格会变吗？

**会变，以购买页为准。** 仓库里的 `fetch_prices.py` 能随时从 Vultr 公开的接口拿到最新价格。

[回到 Vultr VPS价格推荐](#vultr-vps价格推荐三款常用方案)
