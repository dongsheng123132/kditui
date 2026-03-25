# 快递推网站

快递推官网静态网站项目。

## 📁 项目结构

```
快递推网站/
├── index.html          # 主页面（必须上传）
├── images/             # 图片资源目录（必须上传）
│   ├── logo.png
│   ├── banner0.png
│   ├── banner1.png
│   ├── banner2.png
│   ├── step1.png ~ step5.png
│   ├── partner1.jpg
│   └── wechat-qr.jpg
├── upload_oss.py       # OSS上传脚本（不上传）
├── 部署说明.md         # 部署文档（不上传）
└── README.md           # 本文件（不上传）
```

## 🚀 上传到 OSS

### 方法一：使用 Python 脚本（推荐，自动化）

**优势**：
- ✅ 自动过滤不需要的文件
- ✅ 自动配置静态网站托管
- ✅ 显示上传进度和文件列表
- ✅ 可重复执行，适合自动化

**使用步骤**：

1. **安装依赖**：
```bash
pip install oss2
```

2. **配置环境变量**（PowerShell）：
```powershell
$env:OSS_ACCESS_KEY_ID = "你的AccessKeyId"
$env:OSS_ACCESS_KEY_SECRET = "你的AccessKeySecret"
$env:OSS_BUCKET = "kditui"
$env:OSS_ENDPOINT = "https://oss-cn-shenzhen.aliyuncs.com"
```

3. **运行上传脚本**：
```bash
python upload_oss.py
```

脚本会自动：
- 只上传 `index.html` 和 `images/` 目录
- 过滤掉 `新建文件夹/`、`无压缩/`、`部署说明.md` 等不需要的文件
- 配置静态网站托管

### 方法二：使用 OSS Browser（图形化工具）

**优势**：
- ✅ 可视化操作，直观
- ✅ 可以预览文件
- ✅ 适合不熟悉命令行的用户

**缺点**：
- ❌ 需要手动选择文件，容易上传多余文件
- ❌ 不能自动过滤不需要的文件

**使用步骤**：
1. 下载 OSS Browser：[阿里云官方下载](https://help.aliyun.com/document_detail/209974.html)
2. 配置 AccessKey
3. **重要**：只选择以下文件/目录上传：
   - `index.html`
   - `images/` 目录（整个目录）
4. **不要上传**：
   - ❌ `新建文件夹/`
   - ❌ `无压缩/`
   - ❌ `部署说明.md`
   - ❌ `upload_oss.py`
   - ❌ `README.md`

### 方法三：使用 ossutil（命令行工具）

**优势**：
- ✅ 命令行操作，适合自动化
- ✅ 支持断点续传

**缺点**：
- ❌ 需要手动指定上传的文件
- ❌ 配置相对复杂

**使用步骤**：
1. 下载 ossutil：[下载地址](https://help.aliyun.com/document_detail/120075.html)
2. 配置 AccessKey
3. 上传命令：
```bash
# 只上传 index.html
ossutil cp index.html oss://kditui/index.html

# 只上传 images 目录
ossutil cp -r images/ oss://kditui/images/ --update
```

## ⚠️ 上传注意事项

### 必须上传的文件：
- ✅ `index.html` - 网站主页
- ✅ `images/` 目录 - 所有图片资源

### 不要上传的文件/目录：
- ❌ `新建文件夹/` - 临时文件夹
- ❌ `无压缩/` - 未压缩的原始图片
- ❌ `部署说明.md` - 部署文档
- ❌ `upload_oss.py` - 上传脚本
- ❌ `README.md` - 说明文档
- ❌ `.git/` - Git版本控制目录
- ❌ `__pycache__/` - Python缓存目录

## 📝 验证上传

上传完成后，访问你的网站地址，检查：
- ✅ 首页正常显示
- ✅ 所有图片正常加载
- ✅ 轮播图正常切换
- ✅ 没有404错误

如果发现问题，检查：
1. `index.html` 是否在 OSS 根目录
2. `images/` 目录结构是否正确
3. 文件路径是否匹配（区分大小写）

## 🔄 更新网站

修改网站内容后，重新运行 `python upload_oss.py` 即可。

## 📖 详细部署说明

请查看 `部署说明.md` 文件了解完整的部署流程和配置。

