#!/usr/bin/env python3
"""Vultr VPS 价格抓取脚本：从 Vultr 公开的方案接口取全部方案的每月、每小时价格，存成 CSV，并列出每种类型最便宜的几款。

只用 Python 自带的库，不需要 Vultr 账号和 API 密钥（这个接口是公开的）。
用法：
  python3 fetch_prices.py              抓取全部方案，存到 data/vultr-plans-<年-月>.csv，并列出各类型最便宜的 3 款
  python3 fetch_prices.py -t vc2       只列出普通型（vc2）；类型见下面 TYPES
  python3 fetch_prices.py -n 10        每种类型列出最便宜的 10 款
"""
import argparse, csv, datetime, json, os, urllib.request

API = 'https://api.vultr.com/v2/plans?per_page=500'
TYPES = {'vc2': '普通型', 'vhf': '高频型', 'vhp': '高性能型', 'voc': '优化型（独享 CPU）', 'vx1': 'VX1', 'vcg': 'GPU', 'vdm': 'GPU'}
HOURS = {'vx1': 730, 'vcg': 730, 'vdm': 730}  # 每月按多少小时封顶：GPU 和 VX1 是 730，其余 672（Vultr 帮助文档“How am I billed for my servers”）
HEAD = ['方案ID', '类型', 'vCPU', '内存GB', '硬盘GB', '每月流量TB', '每月美元', '每小时美元', '每月封顶小时', '可开机房数', '圣保罗每月美元']

def fetch():
    req = urllib.request.Request(API, headers={'User-Agent': 'vultr-vps-pricing/1.0'})
    return json.loads(urllib.request.urlopen(req, timeout=30).read())['plans']

def rows(plans):
    out = []
    for p in plans:
        sao = (p.get('location_cost') or {}).get('sao', {}).get('monthly_cost', '')
        out.append([p['id'], TYPES.get(p['type'], p['type']), p['vcpu_count'], round(p['ram'] / 1024, 2), p['disk'],
                    round(p['bandwidth'] / 1024, 2), p['monthly_cost'], p['hourly_cost'], HOURS.get(p['type'], 672), len(p['locations']), sao])
    return sorted(out, key=lambda r: (list(TYPES.values()).index(r[1]) if r[1] in TYPES.values() else 99, r[6]))

def main():
    ap = argparse.ArgumentParser(description='抓取 Vultr 全部方案的价格')
    ap.add_argument('-t', '--type', help='只看一种类型，例如 vc2、vhf、vhp、voc、vx1')
    ap.add_argument('-n', type=int, default=3, help='每种类型列出最便宜的几款，默认 3')
    a = ap.parse_args()
    plans = fetch()
    if a.type: plans = [p for p in plans if p['type'] == a.type]
    data = rows(plans)
    os.makedirs('data', exist_ok=True)
    path = os.path.join('data', 'vultr-plans-%s.csv' % datetime.date.today().strftime('%Y-%m'))
    if not a.type:
        with open(path, 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f, lineterminator='\n'); w.writerow(HEAD); w.writerows(data)
        print('已保存 %d 款方案到 %s' % (len(data), path))
    seen = {}
    for r in data:
        if r[6] == 0: continue  # 免费计划另算
        seen.setdefault(r[1], [])
        if len(seen[r[1]]) < a.n: seen[r[1]].append(r)
    for t, rs in seen.items():
        print('\n== %s' % t)
        for r in rs:
            print('  %-26s %s 核 %5s GB 内存 %5s GB 硬盘  每月 $%-8s 每小时 $%-6s %2d 个机房' % (r[0], r[2], r[3], r[4], r[6], r[7], r[9]))

if __name__ == '__main__':
    main()
