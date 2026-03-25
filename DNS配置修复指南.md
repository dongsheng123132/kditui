# DNS 配置修复指南

## 🔍 问题诊断

你的 DNS 记录中：
```
www (CNAME) → kditui.oss-cn-shenzhen.aliyuncs.com
```

这个配置指向的是 **对象存储域名**，直接访问会下载文件而不是显示网页。

## ✅ 解决方案（两种方式）

### 方案A：使用 CDN（推荐，支持 HTTPS）

这是**最佳方案**，需要：

1. **配置 CDN**：
   - 登录 **CDN 控制台** → **域名管理**
   - 添加加速域名：`www.kditui.com`
   - **源站配置**：
     - 源站类型：**OSS域名**
     - 源站地址：选择 Bucket `kditui`（会自动填充）
     - ⚠️ **重要**：**回源Host** 需要设置为静态网站托管域名
       - 回源Host：`kditui.oss-website-cn-shenzhen.aliyuncs.com`
       - 或者：在 **回源配置** → **回源Host** 中手动输入
   
2. **获取 CDN 的 CNAME 地址**：
   - 在 CDN 控制台，找到 `www.kditui.com`
   - 复制 CDN 提供的 **CNAME 地址**（格式类似：`www.kditui.com.w.kunlunea.com` 或类似）

3. **修改 DNS 记录**：
   - 进入 **DNS 解析控制台** → `kditui.com`
   - 找到 `www` 这条 CNAME 记录
   - 点击 **修改**
   - 将 **记录值** 改为 CDN 的 CNAME 地址（不是 OSS 域名）
   - 保存

4. **配置 HTTPS**（在 CDN 中）：
   - CDN 控制台 → **HTTPS配置**
   - 上传 SSL 证书（使用你申请的免费证书）
   - 开启 **强制跳转 HTTPS**

**优点**：
- ✅ 支持 HTTPS
- ✅ 访问速度快（CDN 加速）
- ✅ 配置灵活

### 方案B：直接指向静态网站托管域名（简单但不推荐）

如果**不使用 CDN**，需要：

1. **获取静态网站托管域名**：
   - 进入 **OSS 控制台** → Bucket `kditui`
   - **基础设置** → **静态网站托管**
   - 复制 **访问节点** 地址（格式：`kditui.oss-website-cn-shenzhen.aliyuncs.com`）

2. **修改 DNS 记录**：
   - 进入 **DNS 解析控制台** → `kditui.com`
   - 找到 `www` 这条 CNAME 记录
   - 点击 **修改**
   - 将 **记录值** 改为：`kditui.oss-website-cn-shenzhen.aliyuncs.com`
   - 保存

**缺点**：
- ❌ 不支持 HTTPS
- ❌ 没有 CDN 加速
- ❌ 域名较长

## 📝 操作步骤详解

### 步骤1：检查静态网站托管是否开启

1. 登录阿里云控制台 → **OSS**
2. 选择 Bucket：`kditui`
3. 点击 **基础设置** → **静态网站托管**
4. 确认状态为 **已开启**
5. 记下 **访问节点** 地址（如果使用方案B）

### 步骤2A：如果使用 CDN（推荐）

1. **配置 CDN 加速域名**：
   ```
   CDN 控制台 → 域名管理 → 添加域名
   加速域名：www.kditui.com
   源站类型：OSS域名
   源站地址：kditui.oss-cn-shenzhen.aliyuncs.com
   回源Host：kditui.oss-website-cn-shenzhen.aliyuncs.com  ⚠️ 关键！
   ```

2. **获取 CDN CNAME**：
   - 配置完成后，在 CDN 控制台可以看到 CNAME 地址
   - 格式类似：`www.kditui.com.w.kunlunea.com`

3. **修改 DNS 记录**：
   ```
   DNS 解析 → kditui.com → 找到 www 记录 → 修改
   记录类型：CNAME
   主机记录：www
   记录值：粘贴 CDN 的 CNAME 地址（不是 OSS 域名）
   ```

### 步骤2B：如果不使用 CDN

1. **修改 DNS 记录**：
   ```
   DNS 解析 → kditui.com → 找到 www 记录 → 修改
   记录类型：CNAME
   主机记录：www
   记录值：kditui.oss-website-cn-shenzhen.aliyuncs.com
   ```

### 步骤3：等待 DNS 生效

- DNS 修改后，通常 10 分钟内生效
- TTL 设置为 10 分钟，所以最多等待 10 分钟

### 步骤4：验证

1. 清除浏览器缓存
2. 访问 `http://www.kditui.com` 或 `https://www.kditui.com`
3. 应该看到网页正常显示，而不是下载文件

## ⚠️ 重要提示

### 当前错误的配置：
```
www → kditui.oss-cn-shenzhen.aliyuncs.com  ❌ 对象存储域名
```

### 方案A（CDN）正确配置：
```
www → [CDN的CNAME地址] → CDN → OSS静态网站托管域名
```

### 方案B（直接）正确配置：
```
www → kditui.oss-website-cn-shenzhen.aliyuncs.com  ✅ 静态网站托管域名
```

## 🔧 如果还是不行

检查清单：
- [ ] 静态网站托管已开启
- [ ] DNS 记录已修改并生效
- [ ] 如果使用 CDN，回源Host 设置为静态网站托管域名
- [ ] 清除浏览器缓存
- [ ] 等待 DNS 传播（最多 10 分钟）

## 📞 需要帮助？

如果按照以上步骤操作后仍有问题，请检查：
1. OSS 静态网站托管是否开启
2. CDN 回源配置是否正确
3. DNS 记录是否已生效

