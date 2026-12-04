# -*- coding: utf-8 -*-
"""用 GitHub REST API 批量推送文件到仓库"""
import os, sys, base64, json
sys.path.insert(0, r'C:/Users/aoliao/WorkBuddy/2026-12-05-00-04-31')
from gh_api import api

REPO = 'Aoliaoshamu/thesis-electromagnetism-figures'
ROOT = r'C:/Users/aoliao/WorkBuddy/2026-12-05-00-04-31/thesis_project'

# 收集所有要推送的文件（排除 verify.html 和 skills 内部冗余）
files = []
for dirpath, dirnames, filenames in os.walk(ROOT):
    # 跳过 .git
    dirnames[:] = [d for d in dirnames if d != '.git']
    for fn in filenames:
        if fn == 'verify.html':
            continue
        full = os.path.join(dirpath, fn)
        rel = os.path.relpath(full, ROOT).replace('\\', '/')
        files.append((rel, full))

print('Files to push:', len(files))
for rel, _ in files:
    print('  ', rel)

# 构建 Git Data API 提交（避免多次 create/update file 请求）
# 1. 创建 blobs
tree = []
for rel, full in files:
    with open(full, 'rb') as f:
        data = f.read()
    b = api('POST', f'/repos/{REPO}/git/blobs', {
        'content': base64.b64encode(data).decode(),
        'encoding': 'base64'
    })
    if 'sha' not in b:
        print('BLOB ERR', rel, b); sys.exit(1)
    tree.append({
        'path': rel,
        'mode': '100644',
        'type': 'blob',
        'sha': b['sha']
    })
    print('blob ok', rel)

# 2. 获取当前 HEAD commit 作为 parent，并以其 tree 为 base_tree
ref = api('GET', f'/repos/{REPO}/git/ref/heads/main')
parent_sha = ref['object']['sha']
base_commit = api('GET', f'/repos/{REPO}/git/commits/{parent_sha}')
base_tree_sha = base_commit['tree']['sha']

t = api('POST', f'/repos/{REPO}/git/trees', {'base_tree': base_tree_sha, 'tree': tree})
if 'sha' not in t:
    print('TREE ERR', t); sys.exit(1)

# 3. 创建 commit
c = api('POST', f'/repos/{REPO}/git/commits', {
    'message': '论文插图生成与问卷整合：新增4幅插图、两份问卷附录及生成脚本',
    'tree': t['sha'],
    'parents': [parent_sha]
})
if 'sha' not in c:
    print('COMMIT ERR', c); sys.exit(1)

# 4. 更新 refs/main
r = api('PATCH', f'/repos/{REPO}/git/refs/heads/main', {'sha': c['sha'], 'force': True})
if '_error' in r:
    print('REF ERR', r); sys.exit(1)

print('SUCCESS! Commit SHA:', c['sha'])
print('Repository: https://github.com/' + REPO)
