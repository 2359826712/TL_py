import requests
import zipfile
import os

def download_file(url, local_filename):
    """
    下载HTTP文件到本地

    :param url: 要下载文件的URL
    :param local_filename: 本地文件名（包含路径）
    """
    try:
        with requests.get(url, stream=True) as r:
            r.raise_for_status()
            with open(local_filename, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    f.write(chunk)
        print(f"文件下载完成: {local_filename}")
    except requests.RequestException as e:
        print(f"下载文件时出错: {e}")

def unzip_file(zip_filepath, extract_to_dir):
    """
    解压ZIP文件到指定目录

    :param zip_filepath: ZIP文件的路径
    :param extract_to_dir: 解压到的目录
    """
    try:
        with zipfile.ZipFile(zip_filepath, 'r') as zip_ref:
            zip_ref.extractall(extract_to_dir)
        print(f"文件解压完成: {zip_filepath} 解压到 {extract_to_dir}")
    except zipfile.BadZipFile as e:
        print(f"解压文件时出错: {e}")
    except Exception as e:
        print(f"发生错误: {e}")

def delete_file(file_path):
    """
    删除指定路径的文件

    :param file_path: 要删除的文件的路径
    """
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
            print(f"文件删除成功: {file_path}")
        else:
            print(f"文件不存在: {file_path}")
    except Exception as e:
        print(f"删除文件时出错: {e}")

# 示例用法
if __name__ == "__main__":
    path = os.getcwd()
    url = "http://202.189.9.39:8080/resource.zip"
    local_filename = "file.zip"
    extract_to_dir = os.getcwd()
    extract_to_dir += "\\resource"
    # 下载文件
    download_file(url, local_filename)

    # 确保解压目录存在
    os.makedirs(extract_to_dir, exist_ok=True)

    # 解压文件
    print(f"[info] 解压之文件夹 {extract_to_dir}")
    unzip_file(local_filename, extract_to_dir)
    delete_file(local_filename)
