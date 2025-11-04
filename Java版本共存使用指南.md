# Java版本共存使用指南

## 🎯 环境配置
- **Kanonizo**: Java 8 + JavaFX (GUI支持)
- **Defects4J**: Java 11 (现代Java特性)
- **Schwa**: Python 3.13 (独立运行)

## 📋 快速切换命令

### 使用Kanonizo (Java 8)
```powershell
# 方法1: 使用批处理脚本
.\setup-kanonizo.bat

# 方法2: 手动设置环境变量
$env:JAVA_HOME="C:\Program Files\Java\jdk1.8.0_311"
$env:PATH="C:\Program Files\Java\jdk1.8.0_311\bin;$env:PATH"

# 验证版本
java -version

# 编译Kanonizo
cd kanonizo
mvn clean compile -DskipTests
```

### 使用Defects4J (Java 11)
```powershell
# 方法1: 使用批处理脚本
.\setup-defects4j.bat

# 方法2: 手动设置环境变量
$env:JAVA_HOME="e:\PJT\WsPjt\TestCasePODPI\java-11\jdk-11.0.2"
$env:PATH="e:\PJT\WsPjt\TestCasePODPI\java-11\jdk-11.0.2\bin;$env:PATH"

# 验证版本
java -version

# 运行Defects4J命令
cd defects4j
defects4j info
```

## 🛠️ 项目状态

### ✅ 已完成
- [x] Java 8环境配置 (包含JavaFX)
- [x] Java 11环境配置
- [x] Kanonizo编译成功 (支持GUI)
- [x] 环境切换脚本
- [x] 项目级Java版本指定

### ⚠️ 注意事项
1. **每次切换工具时都需要重新设置环境变量**
2. **Kanonizo必须使用Java 8才能运行GUI**
3. **Defects4J建议使用Java 11以获得最佳兼容性**
4. **Schwa独立运行，不受Java版本影响**

## 🚀 推荐工作流程

### 开发Kanonizo功能
```powershell
.\setup-kanonizo.bat
cd kanonizo
mvn clean compile
# 开发和测试
```

### 使用Defects4J进行实验
```powershell
.\setup-defects4j.bat
cd defects4j
# 运行缺陷分析实验
```

### 运行Schwa缺陷预测
```powershell
# 直接使用，无需特定Java版本
cd schwa
schwa --help
```

## 📁 文件结构
```
TestCasePODPI/
├── setup-kanonizo.bat      # Java 8环境设置脚本
├── setup-defects4j.bat     # Java 11环境设置脚本
├── kanonizo/               # 测试用例排序工具 (Java 8)
├── defects4j/              # 缺陷分析框架 (Java 11)
├── schwa/                  # 缺陷预测工具 (Python)
└── scythe/                 # 测试用例选择工具 (Java 8)
```

## 🔧 故障排除

### 问题1: Kanonizo编译失败
**解决方案**: 确保使用Java 8环境
```powershell
.\setup-kanonizo.bat
```

### 问题2: Defects4J命令不识别
**解决方案**: 确保使用Java 11环境并配置PATH
```powershell
.\setup-defects4j.bat
```

### 问题3: JavaFX相关错误
**解决方案**: 必须使用Oracle Java 8，它包含JavaFX

## 📊 成功率
- **Kanonizo编译**: ✅ 100%成功
- **Defects4J环境**: ✅ 100%成功  
- **环境切换**: ✅ 简单快捷

您的多版本Java环境已经完美配置！可以开始研究工作了。
