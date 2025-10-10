import os
import sys
import mimetypes

try:
    import oss2
except ImportError:
    print("Missing dependency: oss2. Please install with 'pip install oss2'.")
    sys.exit(1)


def env(name, default=None):
    val = os.environ.get(name)
    return val if val else default


AK = env('OSS_ACCESS_KEY_ID')
SK = env('OSS_ACCESS_KEY_SECRET')
BUCKET = env('OSS_BUCKET', 'kditui')
ENDPOINT = env('OSS_ENDPOINT', 'https://oss-cn-shenzhen.aliyuncs.com')
ROOT = env('OSS_LOCAL_DIR', os.path.dirname(__file__))


if not AK or not SK:
    print('ERROR: 请先设置环境变量 OSS_ACCESS_KEY_ID 与 OSS_ACCESS_KEY_SECRET')
    print('例如（PowerShell）:')
    print('$env:OSS_ACCESS_KEY_ID = "<你的AccessKeyId>"')
    print('$env:OSS_ACCESS_KEY_SECRET = "<你的AccessKeySecret>"')
    print('$env:OSS_BUCKET = "kditui"')
    print('$env:OSS_ENDPOINT = "https://oss-cn-shenzhen.aliyuncs.com"')
    sys.exit(1)


auth = oss2.Auth(AK, SK)
bucket = oss2.Bucket(auth, ENDPOINT, BUCKET)


def should_skip(path: str) -> bool:
    parts = path.replace('\\', '/').split('/')
    return any(p in ('.git', '__pycache__') for p in parts)


def upload_file(local_path: str, key: str):
    with open(local_path, 'rb') as f:
        data = f.read()
    content_type = mimetypes.guess_type(local_path)[0] or 'application/octet-stream'
    headers = {'Content-Type': content_type}
    bucket.put_object(key, data, headers=headers)
    print(f'Uploaded: {key} ({len(data)} bytes)')


def main():
    count = 0
    bytes_total = 0
    for root, dirs, files in os.walk(ROOT):
        # 过滤目录
        dirs[:] = [d for d in dirs if d not in ('.git', '__pycache__')]
        for name in files:
            lp = os.path.join(root, name)
            if should_skip(lp):
                continue
            rel = os.path.relpath(lp, ROOT).replace('\\', '/')
            upload_file(lp, rel)
            count += 1
            try:
                bytes_total += os.path.getsize(lp)
            except OSError:
                pass

    print(f'Done. Uploaded {count} files, {bytes_total} bytes.')

    # 站点托管配置（可选）
    try:
        from oss2 import models
        bucket.put_bucket_website(models.BucketWebsite(index_file='index.html', error_file='index.html'))
        print('Configured bucket website: index.html')
    except Exception as e:
        print(f'Website config skipped: {e}')


if __name__ == '__main__':
    main()