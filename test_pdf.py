from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("data/notes.pdf")
docs = loader.load()

print("Pages loaded:", len(docs))

for i, doc in enumerate(docs[:2]):
    print(f"\nPage {i+1}:")
    print(repr(doc.page_content[:200]))