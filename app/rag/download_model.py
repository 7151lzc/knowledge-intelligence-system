from sentence_transformers import SentenceTransformer
import os

MODEL_NAME = "BAAI/bge-base-en-v1.5"
SAVE_PATH = "./models/bge-base"


def download_and_save():
    print("⬇️ 正在下载模型...")

    model = SentenceTransformer(MODEL_NAME)

    os.makedirs(SAVE_PATH, exist_ok=True)
    model.save(SAVE_PATH)

    print(f"✅ 模型已保存到 {SAVE_PATH}")


if __name__ == "__main__":
    download_and_save()