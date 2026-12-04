# -*- coding: utf-8 -*-
"""
生成研究生论文插图 —— 高中物理电磁学核心概念学习进阶研究
依据 scipilot-figure-skill 的出版级规范：
  - 按最终尺寸出图（这里按 300dpi 高分辨率输出 PNG，同时保留清晰线条）
  - 矢量风格：纯色块 + 清晰描边，灰度可读
  - 中文字体统一：标题黑体，正文宋体
  - 一图一论点，配色色盲友好（Okabe-Ito 风格）
"""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(__file__), '..', 'figures')
os.makedirs(OUT, exist_ok=True)

FONT_HEI = 'C:/Windows/Fonts/simhei.ttf'
FONT_SONG = 'C:/Windows/Fonts/simsun.ttc'
FONT_KAI = 'C:/Windows/Fonts/simkai.ttf'

# 色盲友好配色 (Okabe-Ito)
C_BLUE = '#0072B2'
C_ORANGE = '#E69F00'
C_GREEN = '#009E73'
C_RED = '#D55E00'
C_PURPLE = '#CC79A7'
C_GRAY = '#666666'
C_LIGHT = '#F2F2F2'
C_BORDER = '#333333'

SCALE = 3  # 超采样倍数，抗锯齿


def font(path, size):
    return ImageFont.truetype(path, size * SCALE)


def new_canvas(w, h, bg='white'):
    im = Image.new('RGB', (w * SCALE, h * SCALE), bg)
    return im, ImageDraw.Draw(im)


def text_center(d, xy, txt, f, fill=C_BORDER):
    b = d.textbbox((0, 0), txt, font=f)
    w, h = b[2] - b[0], b[3] - b[1]
    d.text((xy[0] * SCALE - w / 2, xy[1] * SCALE - h / 2 - b[1]), txt, font=f, fill=fill)


def text_left(d, xy, txt, f, fill=C_BORDER):
    d.text((xy[0] * SCALE, xy[1] * SCALE - f.size * 0.15), txt, font=f, fill=fill)


def rounded_box(d, box, fill, outline=C_BORDER, width=1.2, radius=8):
    b = tuple(int(v * SCALE) for v in box)
    d.rounded_rectangle(b, radius=radius * SCALE, fill=fill, outline=outline, width=int(width * SCALE))


def arrow(d, p1, p2, color=C_BORDER, width=1.5, head=9):
    d.line([int(p1[0] * SCALE), int(p1[1] * SCALE), int(p2[0] * SCALE), int(p2[1] * SCALE)],
           fill=color, width=int(width * SCALE))
    import math
    ang = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
    for a in (ang + 2.6, ang - 2.6):
        d.line([int(p2[0] * SCALE), int(p2[1] * SCALE),
                int((p2[0] + head * math.cos(a)) * SCALE), int((p2[1] + head * math.sin(a)) * SCALE)],
               fill=color, width=int(width * SCALE))


def save(im, name):
    im = im.resize((im.width // SCALE, im.height // SCALE), Image.LANCZOS)
    p = os.path.join(OUT, name)
    im.save(p, dpi=(300, 300))
    print('saved', p, im.size)


# ---------------------------------------------------------------------------
# 图1  研究技术路线图  (1.4.3 研究思路与技术路线)
# ---------------------------------------------------------------------------
def fig_technical_route():
    W, H = 760, 620
    im, d = new_canvas(W, H)
    f_title = font(FONT_HEI, 17)
    f_stage = font(FONT_HEI, 12)
    f_text = font(FONT_SONG, 11)
    f_small = font(FONT_SONG, 10)

    text_center(d, (W / 2, 28), '研究技术路线图', f_title)

    stages = [
        ('第一阶段\n理论基础建构', ['文献研究：学习进阶、核心概念、概念转变理论',
                                '课标（2003版/2017版）与教材概念梳理',
                                '确定理论基础与研究框架'], C_BLUE),
        ('第二阶段\n核心概念筛选', ['编制教师问卷，调查一线教师',
                                '统计概念选择率，结合课标教材',
                                '确定“磁场”“电磁感应”为核心概念'], C_GREEN),
        ('第三阶段\n现状调查诊断', ['编制学生《物理学习现状调查问卷》',
                                '信效度检验与维度分析',
                                '诊断学生认知层级与学习误区'], C_ORANGE),
        ('第四阶段\n教学设计与实践', ['建构学习进阶教学设计模型',
                                 '五则教学设计 + 两则典型案例',
                                 '课堂实践，采集进阶证据'], C_PURPLE),
        ('第五阶段\n验证修订与结论', ['前后测数据分析，Rasch/层级检验',
                                 '修订进阶框架',
                                 '归纳结论，提出教学建议'], C_RED),
    ]

    y0 = 70
    box_h = 88
    gap = 22
    left = 30
    right_bar_x = 175
    box_w = 495

    for i, (title, items, color) in enumerate(stages):
        y = y0 + i * (box_h + gap)
        # 左侧阶段标签
        rounded_box(d, (left, y, right_bar_x, y + box_h), color, color)
        lines = title.split('\n')
        text_center(d, ((left + right_bar_x) / 2, y + box_h / 2 - 11), lines[0], f_stage, 'white')
        text_center(d, ((left + right_bar_x) / 2, y + box_h / 2 + 12), lines[1], f_stage, 'white')

        # 右侧内容框
        rounded_box(d, (right_bar_x + 18, y, right_bar_x + 18 + box_w, y + box_h), 'white', color, 1.5)
        for j, it in enumerate(items):
            text_left(d, (right_bar_x + 34, y + 17 + j * 25), '• ' + it, f_text, C_BORDER)

        if i < len(stages) - 1:
            arrow(d, ((left + right_bar_x) / 2, y + box_h + 2),
                  ((left + right_bar_x) / 2, y + box_h + gap - 2), C_GRAY, 2, 8)

    save(im, '图1-1 研究技术路线图.png')


# ---------------------------------------------------------------------------
# 图2  科学概念理解发展层级模型  (2.2.2 / 5.1 五级进阶水平)
# ---------------------------------------------------------------------------
def fig_progression_levels():
    W, H = 800, 330
    im, d = new_canvas(W, H)
    f_title = font(FONT_HEI, 17)
    f_level = font(FONT_HEI, 13)
    f_text = font(FONT_SONG, 11)

    text_center(d, (W / 2, 28), '科学概念理解发展层级模型', f_title)

    levels = [
        ('经验', '零散生活经验\n与初中定性结论', C_GRAY),
        ('映射', '现象与概念名称\n建立对应', C_BLUE),
        ('关联', '概念间逻辑关系\n与数量关系', C_GREEN),
        ('概念', '结构化理解并\n解释同类现象', C_ORANGE),
        ('整合', '跨概念整合迁移\n至新技术情境', C_RED),
    ]

    n = len(levels)
    margin = 35
    box_w = (W - 2 * margin - (n - 1) * 18) / n
    y_top = 100
    box_h = 175

    # 进阶方向轴
    arrow(d, (margin, 75), (W - margin, 75), C_BORDER, 2, 11)
    text_center(d, (W / 2, 62), '认知水平由低到高 →', font(FONT_SONG, 11), C_GRAY)

    for i, (name, desc, color) in enumerate(levels):
        x = margin + i * (box_w + 18)
        rounded_box(d, (x, y_top, x + box_w, y_top + 42), color, color)
        text_center(d, (x + box_w / 2, y_top + 21), f'L{i+1}  {name}层级', f_level, 'white')

        rounded_box(d, (x, y_top + 50, x + box_w, y_top + box_h), 'white', color, 1.5)
        lines = desc.split('\n')
        for j, ln in enumerate(lines):
            text_center(d, (x + box_w / 2, y_top + 50 + 40 + j * 24), ln, f_text, C_BORDER)
        # 层级序号圆点
        d.ellipse([int((x + box_w / 2 - 9) * SCALE), int((y_top + box_h - 30) * SCALE),
                   int((x + box_w / 2 + 9) * SCALE), int((y_top + box_h - 12) * SCALE)],
                  fill=color, outline=color)
        text_center(d, (x + box_w / 2, y_top + box_h - 21), str(i + 1), font(FONT_HEI, 10), 'white')

    save(im, '图2-1 科学概念理解发展层级模型.png')


# ---------------------------------------------------------------------------
# 图3  学生问卷维度结构图  (4.1.3 问卷编制)
# ---------------------------------------------------------------------------
def fig_student_questionnaire():
    W, H = 780, 500
    im, d = new_canvas(W, H)
    f_title = font(FONT_HEI, 17)
    f_dim = font(FONT_HEI, 12)
    f_text = font(FONT_SONG, 11)
    f_small = font(FONT_SONG, 10)

    text_center(d, (W / 2, 28), '学生调查问卷维度结构图', f_title)
    text_center(d, (W / 2, 52), '《中学生物理学习现状调查问卷》共25题，李克特五级量表', f_small, C_GRAY)

    dims = [
        ('物理概念学习内驱力', '第1—4题', '学习兴趣与价值认知', C_BLUE),
        ('物理概念学习主动性', '第5—8题', '探究、求助、交流行为', C_GREEN),
        ('物理概念认知理解', '第9—10、13—14题', '联想、定义与概念区分', C_ORANGE),
        ('物理概念关联梳理', '第16、23题', '逻辑顺序与关联梳理', C_PURPLE),
        ('物理概念迁移应用', '第12、15题', '概念应用与迁移解题', '#56B4E9'),
        ('物理概念学习误区', '第11、17—22、24—25题', '套公式、死记硬背', C_RED),
    ]

    # 中心节点
    cx, cy = W / 2, 130
    rounded_box(d, (cx - 130, cy - 28, cx + 130, cy + 28), C_BORDER, C_BORDER)
    text_center(d, (cx, cy - 8), '中学生物理学习现状', f_dim, 'white')
    text_center(d, (cx, cy + 14), '调查问卷（25题）', f_dim, 'white')

    # 主干：中心节点 -> 水平分配线 -> 两侧竖直脊线（走框外侧，不穿过内容）
    trunk_y = 180
    col_w = 340
    gap_x = 60
    total_w = 2 * col_w + gap_x
    x0 = (W - total_w) / 2
    left_spine = x0 - 10
    right_spine = x0 + col_w + gap_x + col_w + 10
    d.line([int((W / 2) * SCALE), int((cy + 28) * SCALE), int((W / 2) * SCALE), int(trunk_y * SCALE)],
           fill=C_GRAY, width=int(2 * SCALE))
    d.line([int(left_spine * SCALE), int(trunk_y * SCALE), int(right_spine * SCALE), int(trunk_y * SCALE)],
           fill=C_GRAY, width=int(2 * SCALE))

    start_y = 214
    row_h = 80
    last_center = start_y + 2 * row_h + 32
    for side, spine in enumerate([left_spine, right_spine]):
        d.line([int(spine * SCALE), int(trunk_y * SCALE), int(spine * SCALE), int(last_center * SCALE)],
               fill=C_GRAY, width=int(2 * SCALE))

    for i, (name, items, desc, color) in enumerate(dims):
        col = i % 2
        row = i // 2
        x = x0 + col * (col_w + gap_x)
        y = start_y + row * row_h
        spine = left_spine if col == 0 else right_spine
        # 水平短接线：从脊线到框侧边
        d.line([int(spine * SCALE), int((y + 32) * SCALE),
                int((x if col == 0 else x + col_w) * SCALE), int((y + 32) * SCALE)],
               fill=color, width=int(1.5 * SCALE))
        d.ellipse([int((spine - 3) * SCALE), int((y + 29) * SCALE),
                   int((spine + 3) * SCALE), int((y + 35) * SCALE)], fill=color)

        rounded_box(d, (x, y, x + col_w, y + 64), 'white', color, 1.5)
        rounded_box(d, (x, y, x + 9, y + 64), color, color, radius=3)
        text_left(d, (x + 20, y + 10), name, f_dim, color)
        text_left(d, (x + 20, y + 36), f'{items}  |  {desc}', f_small, C_BORDER)

    save(im, '图4-1 学生调查问卷维度结构图.png')


# ---------------------------------------------------------------------------
# 图4  基于学习进阶的教学设计模型  (5.1 三阶段模型)
# ---------------------------------------------------------------------------
def fig_design_model():
    W, H = 820, 430
    im, d = new_canvas(W, H)
    f_title = font(FONT_HEI, 17)
    f_stage = font(FONT_HEI, 13)
    f_text = font(FONT_SONG, 11)
    f_small = font(FONT_SONG, 10)

    text_center(d, (W / 2, 28), '基于学习进阶的教学设计模型', f_title)

    stages = [
        ('阶段一', '确定进阶终点', [
            '课标分析：内容要求与素养要求',
            '教材分析：概念序列与编排逻辑',
            '学情分析：认知起点与主要障碍',
            '输出：目标 / 基本问题 / 学生将理解',
        ], C_BLUE),
        ('阶段二', '划分进阶水平', [
            '以表现性任务承载各层级',
            '配套表现性评价与证据',
            '覆盖从起点到终点的完整跨度',
            '输出：五级进阶水平与任务',
        ], C_GREEN),
        ('阶段三', '设计教学过程', [
            '按教学任务 / 教师活动 / 学生活动 / 设计意图四栏展开',
            '每一任务对应某一进阶水平',
            '设计意图说明任务在进阶链中的位置',
            '输出：可实施的教学设计方案',
        ], C_ORANGE),
    ]

    margin = 30
    box_w = (W - 2 * margin - 2 * 45) / 3
    y = 95
    box_h = 290

    for i, (stage, title, items, color) in enumerate(stages):
        x = margin + i * (box_w + 45)

        rounded_box(d, (x, y, x + box_w, y + 46), color, color)
        text_center(d, (x + box_w / 2, y + 23), f'{stage}  {title}', f_stage, 'white')

        rounded_box(d, (x, y + 52, x + box_w, y + box_h), 'white', color, 1.5)
        for j, it in enumerate(items):
            # 自动换行（简单按宽度截断）
            max_chars = 19
            if len(it) > max_chars:
                lines = [it[:max_chars], it[max_chars:]]
            else:
                lines = [it]
            yy = y + 72 + j * 52
            for k, ln in enumerate(lines):
                text_left(d, (x + 14, yy + k * 20), ('• ' if k == 0 else '  ') + ln, f_small, C_BORDER)

        if i < 2:
            arrow(d, (x + box_w + 4, y + 170), (x + box_w + 41, y + 170), C_GRAY, 2.5, 10)

    # 底部闭环说明
    text_center(d, (W / 2, 405), '目标 — 任务 — 评价三位一体，构成相互闭合的设计逻辑', font(FONT_SONG, 11), C_GRAY)
    save(im, '图5-1 基于学习进阶的教学设计模型.png')


# ---------------------------------------------------------------------------
# 图5  教师问卷调查结果统计图  (3.4.3 调查结果)
# ---------------------------------------------------------------------------
def fig_teacher_survey():
    W, H = 820, 480
    im, d = new_canvas(W, H)
    f_title = font(FONT_HEI, 17)
    f_label = font(FONT_SONG, 12)
    f_value = font(FONT_HEI, 11)

    text_center(d, (W / 2, 28), '教师问卷核心概念认同度统计', f_title)

    # 数据来自论文 3.4.3 节及教师问卷分析
    data = [
        ('电场强度', 85.71), ('磁感应强度', 85.71),
        ('电势与电势差', 71.43), ('电动势', 71.43),
        ('电场', 64.29), ('电磁感应', 64.29),
        ('安培力', 64.29), ('洛伦兹力', 64.29),
        ('楞次定律', 57.14), ('磁场', 50.00),
    ]

    left_x = 150
    right_x = 730
    axis_y_top = 75
    axis_y_bottom = 420
    bar_h = 26
    gap = 9
    plot_w = right_x - left_x

    # 网格与刻度
    for tick in range(0, 101, 20):
        x = left_x + plot_w * tick / 100
        d.line([int(x * SCALE), int(axis_y_top * SCALE), int(x * SCALE), int(axis_y_bottom * SCALE)],
               fill='#DDDDDD', width=1 * SCALE)
        text_center(d, (x, axis_y_bottom + 16), str(tick) + '%', font(FONT_SONG, 10), C_GRAY)

    for i, (name, val) in enumerate(data):
        y = axis_y_top + 8 + i * (bar_h + gap)
        text_left(d, (left_x - 10 - len(name) * 12, y + bar_h / 2), name, f_label, C_BORDER)
        w = plot_w * val / 100
        color = C_BLUE if val >= 70 else (C_GREEN if val >= 60 else C_ORANGE)
        rounded_box(d, (left_x, y, left_x + w, y + bar_h), color, color, radius=3)
        text_left(d, (left_x + w + 6, y + bar_h / 2 - 7), f'{val:.2f}%', f_value, color)

    text_center(d, (W / 2, H - 20), '图注：数据来源于一线高中物理教师问卷调查（有效样本14份）', font(FONT_SONG, 10), C_GRAY)
    save(im, '图3-1 教师问卷核心概念认同度统计.png')


if __name__ == '__main__':
    fig_technical_route()
    fig_progression_levels()
    fig_student_questionnaire()
    fig_design_model()
    fig_teacher_survey()
    print('ALL FIGURES GENERATED')
