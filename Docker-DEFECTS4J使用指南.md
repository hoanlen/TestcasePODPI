# Docker DEFECTS4J 使用指南

## 🎯 概述

使用Docker运行DEFECTS4J，无需配置WSL，一键启动完整的Linux环境。

## 🚀 快速开始

### 1. 启动Docker Desktop
- 从开始菜单启动Docker Desktop
- 等待状态变为绿色（完全启动）
- 确保Docker Engine正在运行

### 2. 测试环境
```batch
# 运行测试脚本
.\test-defects4j-docker.bat
```

### 3. 交互式使用
```batch
# 启动交互式Shell
.\defects4j-shell.bat
```

## 📋 可用脚本

| 脚本文件 | 功能 | 用法 |
|---------|------|------|
| `test-defects4j-docker.bat` | 快速测试DEFECTS4J功能 | 验证安装是否成功 |
| `defects4j-shell.bat` | 交互式Shell | 长期开发和实验 |
| `start-defects4j-docker.bat` | 标准启动脚本 | 包含完整检查流程 |

## 🔧 基本使用

### 在Docker容器中使用DEFECTS4J

```bash
# 进入交互式Shell
.\defects4j-shell.bat

# 在容器内执行命令
defects4j info                    # 查看版本信息
defects4j projects               # 查看可用项目
defects4j project_info -p Lang   # 查看Lang项目详情
```

### 文件共享

- **Windows路径**: `e:\PJT\WsPjt\TestCasePODPI`
- **Docker路径**: `/workspace`
- **自动同步**: 在Windows中的修改会立即在Docker中可见

### 常用DEFECTS4J命令

```bash
# 查看所有项目
defects4j projects

# 查看项目详情
defects4j project_info -p Math

# 查看项目的缺陷列表
defects4j bids -p Math

# 签出特定版本的缺陷
defects4j checkout -p Math -v 1f -w /workspace/math-1f

# 编译项目
defects4j compile -w /workspace/math-1f

# 运行测试
defects4j test -w /workspace/math-1f

# 运行特定测试
defects4j test -w /workspace/math-1f -t org.apache.commons.math3.util.MathUtilsTest
```

## 🎨 与其他工具集成

### 1. 与Schwa集成
```bash
# 在Docker容器中运行Schwa缺陷预测
cd /workspace
schwa analyze /workspace/math-1f/src

# 使用预测结果进行测试排序
kanonizo --algorithm gclef --defect-prediction schwa_output.json
```

### 2. 与Kanonizo集成
```bash
# 导出DEFECTS4J数据供Kanonizo使用
defects4j export -p Math -v 1f -f csv -o /workspace/math-data.csv

# 在Windows中使用Kanonizo处理数据
.\setup-kanonizo.bat
cd kanonizo
mvn exec:java -Dexec.mainClass="org.kanonizo.Main" -Dexec.args="--data ../math-data.csv"
```

## 📊 实验工作流

### 完整的G-clef复现实验

1. **准备数据**
```bash
# 在Docker中签出项目
.\defects4j-shell.bat
defects4j checkout -p Lang -v 1f -w /workspace/lang-1f
defects4j compile -w /workspace/lang-1f
```

2. **运行Schwa缺陷预测**
```bash
# 在Windows中运行Schwa
cd schwa
schwa analyze e:\PJT\WsPjt\TestCasePODPI\lang-1f\src
```

3. **应用G-clef排序**
```bash
# 在Windows中运行Kanonizo
.\setup-kanonizo.bat
cd kanonizo
mvn exec:java -Dexec.mainClass="org.kanonizo.Main" \
  -Dexec.args="--algorithm gclef --source ../lang-1f/src --test ../lang-1f/test --defect-prediction ../schwa-output.json"
```

4. **评估结果**
```bash
# 在Docker中验证测试结果
.\defects4j-shell.bat
defects4j test -w /workspace/lang-1f -t prioritized_test_list.txt
```

## 🛠️ 故障排除

### 常见问题

1. **Docker Desktop未启动**
   - 确保Docker Desktop正在运行
   - 检查系统托盘中的Docker图标

2. **权限问题**
   - 以管理员身份运行PowerShell
   - 检查文件共享设置

3. **端口冲突**
   - Docker容器使用独立环境，通常无端口冲突
   - 如需Web界面，可添加端口映射：`-p 8080:8080`

4. **内存不足**
   - 在Docker Desktop中增加内存分配
   - 建议至少4GB内存用于DEFECTS4J

### 性能优化

```bash
# 使用更快的存储卷
docker run -it --rm ^
    --mount type=bind,source=e:\PJT\WsPjt\TestCasePODPI,target=/workspace ^
    -w /workspace ^
    woffee/defects4j:latest ^
    /bin/bash
```

## 📈 优势对比

| 方案 | 优点 | 缺点 | 推荐度 |
|------|------|------|--------|
| **Docker** | 环境隔离、一键部署、跨平台 | 需要Docker Desktop | ⭐⭐⭐⭐⭐ |
| WSL | 原生Linux性能 | 配置复杂、版本冲突 | ⭐⭐⭐ |
| 虚拟机 | 完全控制 | 资源占用大 | ⭐⭐ |

## 🎯 结论

Docker是运行DEFECTS4J的最佳选择：
- ✅ 零配置启动
- ✅ 完整Linux环境
- ✅ 与Windows工具无缝集成
- ✅ 研究环境可重现

现在您可以专注于论文复现，而不是环境配置！
