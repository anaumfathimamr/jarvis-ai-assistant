def load_knowledge_base(file_path):
    with open(file_path, "r") as file:
        documents = file.readlines()
    return [doc.strip() for doc in documents if doc.strip()]
