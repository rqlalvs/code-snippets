def search(query, documents, index, k1=1.5, b=0.75):
 terms = tokenize(query)
 scores = []
for i, doc_terms in enumerate(index["corpus"]):
 score = 0.0
 tf_map = Counter(doc_terms)
 dl = len(doc_terms)
for term in terms:
 if term not in tf_map:
 continue
 tf = tf_map[term]
 df = index["df"].get(term, 0)
 idf = math.log((index["n"] - df + 0.5) / (df + 0.5) + 1)
 numerator = tf * (k1 + 1)
 denominator = tf + k1 * (1 - b + b * dl / index["avg_len"])
 score += idf * (numerator / denominator)
if score > 0:
 scores.append((i, score))
return sorted(scores, key=lambda x: x[1], reverse=True)