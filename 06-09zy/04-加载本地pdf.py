import os
import sys
import requests
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

def mineru_upload_file_demo():
    token = os.getenv("MINERU_TOKEN")
    if not token:
        raise RuntimeError("环境变量 MINERU_TOKEN 未读取到")

    url = "https://mineru.net/api/v4/file-urls/batch"
    headers = {
        "Content-Type": "application/json; charset=utf-8",
        "Authorization": f"Bearer {token.strip()}",
    }


    file_paths = [
        Path(r"D:\uv_mon\langchain-course\06-09zy\test_mini.pdf")
    ]

    files_info = []
    for p in file_paths:
        if not p.exists():
            raise FileNotFoundError(f"文件不存在: {p.resolve()}")
        files_info.append({"name": p.name, "data_id": f"data_{len(files_info)}"})

    data = {"files": files_info, "model_version": "vlm"}
    resp = requests.post(url, headers=headers, json=data, timeout=30)

    if resp.status_code != 200 or resp.json().get("code") != 0:
        print(f"申请上传地址失败：{resp.text}")
        return None

    result = resp.json()
    batch_id = result["data"]["batch_id"]
    upload_urls = result["data"]["file_urls"]
    print(f"batch_id: {batch_id}")

    for idx, up_url in enumerate(upload_urls):
        file = file_paths[idx]
        with file.open("rb") as f:
            res = requests.put(up_url, data=f, timeout=120)
        print(f"{file.name} 上传成功" if res.status_code == 200 else f"{file.name} 上传失败")

    return batch_id

if __name__ == "__main__":
    mineru_upload_file_demo()