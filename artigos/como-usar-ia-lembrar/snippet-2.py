def append(artifact):
 with open(CATALOG_PATH, "a", encoding="utf-8") as f:
 f.write(json.dumps(artifact, ensure_ascii=False) + "\n")
def read_all():
 with open(CATALOG_PATH, "r", encoding="utf-8") as f:
 return [json.loads(l) for l in f if l.strip()]