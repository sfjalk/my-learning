#!/usr/bin/env python3
"""为每张图片生成同名 .txt 标签文件（内容为类别索引）。

用法：在工作区根目录运行 `python make_label_txts.py`。
"""
import os


def main(root='data/hymenoptera_data'):
    # 支持 train/val 两级目录，也可直接传入 train 路径
    if not os.path.exists(root):
        print('找不到目录:', root)
        return

    # 寻找第一级子目录（例如 train, val）或直接类别文件夹
    children = sorted([d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d))])
    # 如果目录下有 train/val 之类，进入 train
    target_dirs = []
    if 'train' in children or 'val' in children:
        for part in ['train', 'val']:
            p = os.path.join(root, part)
            if os.path.isdir(p):
                target_dirs.append(p)
    else:
        target_dirs = [root]

    total = 0
    classes = set()

    for tdir in target_dirs:
        classes_in_dir = sorted([d for d in os.listdir(tdir) if os.path.isdir(os.path.join(tdir, d))])
        class_to_idx = {c: i for i, c in enumerate(classes_in_dir)}
        print(f'处理目录: {tdir}，类别映射: {class_to_idx}')

        for cls in classes_in_dir:
            cls_dir = os.path.join(tdir, cls)
            for fname in os.listdir(cls_dir):
                if not fname.lower().endswith(('.jpg', '.jpeg', '.png')):
                    continue
                img_path = os.path.join(cls_dir, fname)
                label_path = os.path.splitext(img_path)[0] + '.txt'
                with open(label_path, 'w', encoding='utf-8') as f:
                    f.write(str(class_to_idx[cls]))
                total += 1
                classes.add(cls)

    print(f'已为 {total} 张图片生成 .txt（类别数 {len(classes)}）')


if __name__ == '__main__':
    main()
