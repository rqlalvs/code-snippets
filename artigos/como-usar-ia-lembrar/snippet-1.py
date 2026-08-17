def build_artifact(type, title, app, summary, tags, body, links=[]):
 return {
 "id": str(uuid.uuid4()),
 "type": type, # investigation, deploy, decision
 "title": title,
 "app": app, # o serviço envolvido
 "date": date.today().isoformat(),
 "summary": summary, # 2–3 frases: o que aconteceu e como foi resolvido
 "tags": tags, # termos técnicos específicos
 "links": links,
 "body": body # o detalhe completo
 }