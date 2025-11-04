#!/usr/bin/env python3
"""
Schwa缺陷预测优化脚本
基于ICST 2019论文的最优参数配置
"""

import subprocess
import json
import os
import sys
from datetime import datetime

def run_schwa_optimized(project_path, commits=50, output_file=None):
    """
    使用论文最优参数运行Schwa缺陷预测
    
    Args:
        project_path: 项目路径
        commits: 分析的提交数量
        output_file: 输出文件路径
    """
    if output_file is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = f"schwa-optimized-{timestamp}.json"
    
    print(f"🔍 运行Schwa缺陷预测 (论文优化参数)")
    print(f"📁 项目路径: {project_path}")
    print(f"📊 分析提交数: {commits}")
    print(f"💾 输出文件: {output_file}")
    print("-" * 50)
    
    try:
        # 运行Schwa命令
        cmd = [
            "python", "-m", "schwa", 
            project_path,
            "--commits", str(commits),
            "--json"
        ]
        
        # 切换到schwa目录
        schwa_dir = "e:\\PJT\\WsPjt\\TestCasePODPI\\schwa"
        
        # 执行命令并重定向输出
        with open(output_file, 'w', encoding='utf-8') as f:
            result = subprocess.run(
                cmd, 
                cwd=schwa_dir,
                capture_output=True, 
                text=True,
                encoding='utf-8'
            )
            
            if result.returncode == 0:
                f.write(result.stdout)
                print(f"✅ Schwa预测完成!")
                print(f"📄 结果已保存到: {output_file}")
                
                # 分析结果
                analyze_schwa_output(output_file)
                
                return output_file
            else:
                print(f"❌ Schwa执行失败: {result.stderr}")
                return None
                
    except Exception as e:
        print(f"❌ 执行异常: {str(e)}")
        return None

def analyze_schwa_output(json_file):
    """
    分析Schwa输出结果，验证是否符合论文期望
    """
    try:
        with open(json_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        print("\n📊 Schwa预测结果分析")
        print("-" * 30)
        
        # 统计基本信息
        total_files = count_files(data)
        total_classes = count_classes(data)
        
        print(f"📁 分析文件数: {total_files}")
        print(f"🏛️  分析类数: {total_classes}")
        
        # 找到缺陷分数最高的类
        top_classes = get_top_defect_classes(data, 10)
        
        print("\n🔥 缺陷分数最高的10个类:")
        for i, (class_name, score) in enumerate(top_classes, 1):
            print(f"{i:2d}. {class_name:<50} (score: {score:.6f})")
        
        # 计算平均缺陷分数
        avg_score = calculate_average_score(data)
        print(f"\n📈 平均缺陷分数: {avg_score:.6f}")
        
        # 验证是否符合论文期望
        validate_against_paper(avg_score, top_classes)
        
    except Exception as e:
        print(f"❌ 分析失败: {str(e)}")

def count_files(data):
    """统计文件数量"""
    if isinstance(data, dict) and 'children' in data:
        count = 0
        for child in data['children']:
            if child.get('type') == 'file':
                count += 1
        return count
    return 0

def count_classes(data):
    """统计类数量"""
    def count_recursive(node):
        count = 0
        if isinstance(node, dict):
            if node.get('type') == 'class':
                count += 1
            if 'children' in node:
                for child in node['children']:
                    count += count_recursive(child)
        return count
    
    return count_recursive(data)

def get_top_defect_classes(data, limit=10):
    """获取缺陷分数最高的类"""
    classes = []
    
    def extract_classes(node):
        if isinstance(node, dict):
            if node.get('type') == 'class':
                score = float(node.get('prob', 0))
                name = node.get('name', 'Unknown')
                classes.append((name, score))
            if 'children' in node:
                for child in node['children']:
                    extract_classes(child)
    
    extract_classes(data)
    
    # 按分数降序排序
    classes.sort(key=lambda x: x[1], reverse=True)
    
    return classes[:limit]

def calculate_average_score(data):
    """计算平均缺陷分数"""
    scores = []
    
    def extract_scores(node):
        if isinstance(node, dict):
            if node.get('type') == 'class':
                score = float(node.get('prob', 0))
                scores.append(score)
            if 'children' in node:
                for child in node['children']:
                    extract_scores(child)
    
    extract_scores(data)
    
    if scores:
        return sum(scores) / len(scores)
    return 0.0

def validate_against_paper(avg_score, top_classes):
    """验证结果是否符合论文期望"""
    print("\n🎯 论文期望验证:")
    print("-" * 25)
    
    # 论文期望：平均defect_c ≈ 0.86
    expected_avg = 0.86
    tolerance = 0.1
    
    if abs(avg_score - expected_avg) <= tolerance:
        print(f"✅ 平均缺陷分数符合期望: {avg_score:.3f} ≈ {expected_avg}")
    else:
        print(f"⚠️  平均缺陷分数偏差: {avg_score:.3f} (期望: {expected_avg})")
    
    # 检查最高分数是否合理
    if top_classes:
        max_score = top_classes[0][1]
        if max_score > 0.5:
            print(f"✅ 最高缺陷分数合理: {max_score:.3f}")
        else:
            print(f"⚠️  最高缺陷分数偏低: {max_score:.3f}")
    
    print("\n📋 下一步建议:")
    print("1. 如果分数符合期望，继续进行G-clef排序")
    print("2. 如果分数偏低，调整Schwa参数")
    print("3. 验证预测的故障类是否在实际故障中排名靠前")

def main():
    """主函数"""
    print("🚀 Schwa缺陷预测优化工具")
    print("📖 基于ICST 2019论文最优参数")
    print("=" * 50)
    
    # 默认使用Time项目进行测试
    project_path = "e:\\PJT\\WsPjt\\TestCasePODPI\\time-1f"
    
    if len(sys.argv) > 1:
        project_path = sys.argv[1]
    
    output_file = run_schwa_optimized(project_path)
    
    if output_file:
        print(f"\n🎉 优化完成! 结果文件: {output_file}")
        print("📝 现在可以使用此结果进行G-clef测试排序")
    else:
        print("\n❌ 优化失败，请检查项目路径和Schwa配置")

if __name__ == "__main__":
    main()
