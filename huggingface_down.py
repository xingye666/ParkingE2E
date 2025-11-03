from transformers import AutoModel, AutoTokenizer

# 下载并加载模型
model_name = "bert-base-uncased"
model = AutoModel.from_pretrained(model_name)
tokenizer = AutoTokenizer.from_pretrained(model_name)

# 只下载不加载
model = AutoModel.from_pretrained(model_name, local_files_only=False)
