# -*- coding: utf-8 -*-
def edit(p, pairs):
    raw = open(p, 'rb').read().decode('utf-8')
    for old, new in pairs:
        assert raw.count(old) == 1, f"{p}: {old[:60]!r} x{raw.count(old)}"
        raw = raw.replace(old, new)
    open(p, 'wb').write(raw.encode('utf-8'))
    print(f"OK {p} ({len(pairs)}处)")

en_writing = 'public/en/writing/index.html'

pairs = []
pairs.append((
    '<h3>Doing content alone? Build a pipeline first</h3>',
    '<h3>The fastest way to learn AI is to start from a real task, not a tutorial</h3>'))
pairs.append((
    "<p>Many people get stuck in the same place with content: every Monday you open a blank document, rethink the topic, dig up the same sources, and forget the approach that worked last time. It's not that you write slowly — you start from zero each time. This article breaks it into three layers: a reusable library, letting conversations accumulate, and turning output into a pipeline.</p>",
    '<p>Hoarding tutorials still leaves you unable to use AI, because tutorials arrange the examples for you. Flip it around: pick one task you already need to do this week, let AI into that task, and write the prompt with the four-part set — goal, context, format, example.</p>'))
pairs.append((
    '<h3>Rewrote your resume ten times with no reply? The problem is rarely the wording</h3>',
    '<h3>Taking over a team: what to do in the first 30 days is not restructure</h3>'))
pairs.append((
    '<p>The most time-consuming part of a resume is often the wording, but recruiters spend only ten-odd seconds on it. Few replies usually come down to three structural problems: an unclear target, weak evidence, and the wrong priorities.</p>',
    '<p>The most common mistake when taking over a team is restructuring too soon. A workable order: spend two to three weeks mapping people and information, then adjust process, and touch structure last — three directly actionable steps drawn from 15+ years in HR and 12+ years in frontline sales management.</p>'))
pairs.append((
    '<h3>The costliest mistake in sales: treating \u201cneed\u201d as \u201cbudget\u201d</h3>',
    "<h3>Decision stuck? You don't need more information — you need width, depth, and height</h3>"))
pairs.append((
    "<p>Many deals stall at the end not because the product is weak, but because \u201cwhat they need\u201d got mixed up with \u201cwhat they'll buy.\u201d Need, budget, and decision authority are three separate things — conflate them and the later you quote, the weaker your position.</p>",
    '<p>Going with your gut is fine for small calls; the danger is doing it for big ones. Break a decision into width (a benefits-and-costs list), depth (how far to quantify), and height (opportunity cost and time window) so the effort matches the risk.</p>'))

edit(en_writing, pairs)

who_og = ('content="云月峻岭是杜淳滢 Jessie 的个人实践与记录空间，聚焦职场成长记录、管理数字化实践与营销业绩观察三个方向；'
          '她常驻上海·宁波，拥有 15 年+ 人力资源与 12 年+ 销售管理一线经验。" property="og:description"')
who_og_new = ('content="云月峻岭是杜淳滢 Jessie 的个人实践与记录空间，聚焦职场成长记录、管理数字化实践与营销业绩观察三个方向；'
              '她常驻上海·宁波，拥有 15 年+ 人力资源与 12 年+ 销售管理一线经验。'
              '云月峻岭不是机构，个案 100% 脱敏，不承诺结果。微信 yunlinyue，官网 yunyuejunling.com。" property="og:description"')
edit('public/who/index.html', [(who_og, who_og_new)])
