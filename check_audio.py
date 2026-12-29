# -*- coding: utf-8 -*-
"""TheFaithy 听力音频包自检工具（纯本地，双击或 python check_audio.py 运行均可）。"""
import json, sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

here = Path(__file__).resolve().parent

def load_manifest(base):
    mp = base / 'manifest.json'
    if not mp.is_file():
        return None
    return json.loads(mp.read_text(encoding='utf-8'))

def count_files(base, manifest):
    ok, missing = 0, []
    for item in manifest.get('files', []):
        rel = item['path']
        fp = base / Path(rel)
        if fp.is_file() and (item.get('size', 0) == 0 or fp.stat().st_size == item['size']):
            ok += 1
        else:
            # Windows 下大小写差异兼容
            cand = base
            found = True
            for part in rel.split('/'):
                if not cand.is_dir():
                    found = False; break
                matches = [c for c in cand.iterdir() if c.name.lower() == part.lower()]
                if not matches:
                    found = False; break
                cand = matches[0]
            if found and cand.is_file():
                ok += 1
            else:
                missing.append(rel)
    return ok, missing

def find_repo_root(p):
    for cand in [p] + list(p.parents):
        if (cand / 'src' / 'server.py').is_file():
            return cand
    return None

def main():
    print('=== TheFaithy 听力音频包自检 ===')
    mf = load_manifest(here)
    if mf is None:
        print('未在本文件所在目录找到 manifest.json，请确认 check_audio.py 与音频文件夹放在一起。')
        return 1
    total_expected = mf.get('expected_total', 0)
    ok_here, miss_here = count_files(here, mf)
    print(f'1) 包内自检：本包应收录音频 {mf["files_count"]} 个（清单大小 {mf["total_mb"]:.1f} MB），当前核对通过 {ok_here} 个。')
    if miss_here:
        print(f'   警告：包内有 {len(miss_here)} 个文件缺失或大小不符（前 10 个）：')
        for x in miss_here[:10]:
            print('   -', x)
        print('   若是刚下载完，可能是网盘尚未下载完整，请补齐后重跑本脚本。')
    else:
        print('   包内文件全部齐全！')

    repo = find_repo_root(here)
    if repo:
        print(f'\n2) 仓库位置自检：已检测到仓库 {repo}')
        candidates = []
        txt = repo / 'listening_audio_dir.txt'
        if txt.is_file():
            p_str = txt.read_text(encoding='utf-8', errors='replace').strip().splitlines()
            if p_str and p_str[0].strip():
                candidates.append(('listening_audio_dir.txt 指定目录', Path(p_str[0].strip())))
        candidates.append(('根目录 listening_audio/', repo / 'listening_audio'))
        candidates.append(('src/subsys/listening_audio/（程序内缓存）', repo / 'src' / 'subsys' / 'listening_audio'))
        for label, d in candidates:
            if not d.is_dir():
                print(f'   - {label}：目录不存在（{d}）')
                continue
            sub = d
            ok_d, miss_d = count_files(sub, mf)
            print(f'   - {label}：找到 {ok_d} 个音频（目录 {d}）')
            if ok_d == mf['files_count']:
                print('   ✔ 路径已正确配置！重启本地 server.py 后刷新听力题目页即可播放。')
                return 0
            # 多套一层目录检测
            nested = [c for c in d.iterdir() if c.is_dir() and (c / 'P1').is_dir()]
            if nested:
                print(f'   提示：发现多套了一层文件夹（{nested[0].name}），请把该层里面的 P1、P2 等文件夹上移一层，或直接改用 listening_audio_dir.txt 指向该层目录。')
        print('   请参照 README.md 把分类文件夹放到根目录 listening_audio/ 下，或用 listening_audio_dir.txt 指向你的存放目录。')
    else:
        print('\n未在父级目录检测到仓库（src/server.py）。如尚未放进仓库目录，包内文件完整即可；放好后再运行一次可检查路径配置。')
    return 0

if __name__ == '__main__':
    sys.exit(main())
