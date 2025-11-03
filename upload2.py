from huggingface_hub import HfApi, login
from pathlib import Path
import os

def upload_model_safely():
    # 1. 登录
     # 替换为您的 Token
    token = os.getenv("HF_TOKEN")  # 从环境变量读取
    login(token=token)
    
    # 2. 获取当前用户名
    api = HfApi()
    try:
        user_info = api.whoami()
        your_username = user_info["name"]
        print(f"👤 当前用户: {your_username}")
    except Exception as e:
        print(f"❌ 无法获取用户信息: {e}")
        return
    
    # 3. 使用个人命名空间
    repo_name = "bert-base-uncased-copy"
    repo_id = f"{your_username}/{repo_name}"
    
    try:
        # 4. 创建仓库
        print(f"🔄 正在创建仓库: {repo_id}")
        api.create_repo(
            repo_id=repo_id,
            repo_type="model",
            exist_ok=True,
            private=True  # 先设为私有，上传后可改为公开
        )
        print("✅ 仓库创建成功")
        
        # 5. 上传模型文件
        cache_base = Path.home() / ".cache" / "huggingface" / "hub"
        model_dir_name = "models--bert-base-uncased"
        snapshot_path = cache_base / model_dir_name / "snapshots"
        
        if snapshot_path.exists():
            snapshots = list(snapshot_path.iterdir())
            if snapshots:
                model_path = snapshots[0]
                print(f"📁 找到模型文件，开始上传...")
                
                api.upload_folder(
                    folder_path=str(model_path),
                    repo_id=repo_id,
                    commit_message="Upload bert-base-uncased copy"
                )
                
                print(f"🎉 上传完成!")
                print(f"🔗 访问地址: https://huggingface.co/{repo_id}")
                return
        
        print("❌ 未找到模型缓存文件")
        
    except Exception as e:
        print(f"❌ 操作失败: {e}")

# 执行上传
upload_model_safely()
