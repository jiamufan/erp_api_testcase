#!/usr/bin/env python3
# 清理缓存的脚本
import os
import sys
import shutil


def clean_python_cache():
    """清理 Python 缓存文件"""
    print("🧹 清理 Python 缓存文件...")

    deleted_count = 0
    for root, dirs, files in os.walk('.'):
        # 删除 __pycache__ 目录
        if '__pycache__' in dirs:
            cache_dir = os.path.join(root, '__pycache__')
            try:
                shutil.rmtree(cache_dir)
                print(f"✅ 删除: {cache_dir}")
                deleted_count += 1
            except Exception as e:
                print(f"❌ 删除失败 {cache_dir}: {e}")

        # 删除 .pyc 文件
        for file in files:
            if file.endswith('.pyc'):
                file_path = os.path.join(root, file)
                try:
                    os.remove(file_path)
                    print(f"✅ 删除: {file_path}")
                    deleted_count += 1
                except Exception as e:
                    print(f"❌ 删除失败 {file_path}: {e}")

    print(f"🧹 共清理 {deleted_count} 个缓存文件/目录")
    return deleted_count


if __name__ == '__main__':
    clean_python_cache()