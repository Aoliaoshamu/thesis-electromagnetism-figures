# -*- coding: utf-8 -*-
"""将插图与问卷附录插入论文。从文档末尾往前插入，避免索引漂移。"""
import subprocess, json, os

ED = r'C:/Users/aoliao/AppData/Local/Programs/WorkBuddy/resources/app.asar.unpacked/resources/plugins/workbuddy-builtin/skills/workbuddy-local-office-edit/edsdk.py'
FID = 'C:/Users/aoliao/WorkBuddy/2026-12-05-00-04-31/thesis_project/docs/论文_插图问卷整合版.docx'
ROOT = r'C:/Users/aoliao/WorkBuddy/2026-12-05-00-04-31/thesis_project'

def call(tool, args):
    cmd = ['python3', ED, 'call', tool, '--json', json.dumps(args, ensure_ascii=False)]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
    out = r.stdout.strip()
    print(f'[{tool}]', out[:200])
    if '"ok": false' in out or 'error' in out.lower()[:100]:
        print('  STDERR:', r.stderr[:300])
    return out

def find(text, nth=0):
    out = subprocess.run(['python3', ED, 'call', 'doc_find', '--json',
                          json.dumps({'file_id': FID, 'text': text}, ensure_ascii=False)],
                         capture_output=True, text=True, encoding='utf-8').stdout
    d = json.loads(out)
    locs = [x for x in d.get('locations', []) if x['begin'] > 20000]  # 跳过目录区
    return locs[nth]['begin'] if locs else None

def insert_figure(idx, img_name, caption):
    """在 idx 处插入图片 + 图题（图片独占一段，图题居中）"""
    path = os.path.join(ROOT, 'figures', img_name).replace('\\', '/')
    # 先插图
    call('doc_insert_image', {'file_id': FID, 'idx': idx, 'image_path': path, 'w': 560})
    # 图题段落：插入到图片之后（idx+1）
    call('doc_insert_paragraph_with_text', {
        'file_id': FID, 'idx': idx + 1,
        'text': caption,
        'text_format': {'font_size': 10.5, 'font_family': '宋体'},
        'paragraph_property': {'jc': 'center', 'spacing_before': 4, 'spacing_after': 8}
    })

# ============ 1) 文档末尾：插入两份问卷附录 ============
last = subprocess.run(['python3', ED, 'call', 'doc_get_last_operable_pos', '--json',
                       json.dumps({'file_id': FID})], capture_output=True, text=True, encoding='utf-8').stdout
pos = json.loads(last)['position']
print('LAST POS:', pos)
md_path = os.path.join(ROOT, 'docs', 'appendices.md').replace('\\', '/')
call('doc_insert_markdown', {'file_id': FID, 'idx': pos, 'markdown': 'file://' + md_path})

# ============ 2) 5.2 教学设计模型处插入图5-1 ============
p = find('5.2 基于学习进阶的教学设计模型') or find('5.2基于学习进阶的教学设计模型')
if p:
    insert_figure(p + 14, '图5-1 基于学习进阶的教学设计模型.png', '图5-1 基于学习进阶的教学设计模型')

# ============ 3) 4.1.3 问卷编制处插入图4-1 ============
p = find('4.1.3')
if p:
    insert_figure(p + 6, '图4-1 学生调查问卷维度结构图.png', '图4-1 学生调查问卷维度结构图')

# ============ 4) 2.2.2 层级模型处插入图2-1 ============
p = find('2.2.2科学概念理解的发展层级模型')
if p:
    insert_figure(p + 20, '图2-1 科学概念理解发展层级模型.png', '图2-1 科学概念理解发展层级模型')

# ============ 5) 1.4.3 研究思路与技术路线处插入图1-1 ============
p = find('1.4.3研究思路与技术路线')
if p:
    insert_figure(p + 14, '图1-1 研究技术路线图.png', '图1-1 研究技术路线图')

# ============ 保存 ============
call('save_file', {'file_id': FID, 'file_path': FID})
print('DONE')
