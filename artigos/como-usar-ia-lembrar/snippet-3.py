def emit(type, title, app, summary, tags, body, links=None):
 required = ["type", "title", "app", "summary", "tags", "body"]
 missing = [f for f in required if not locals().get(f)]
 if missing:
 print(f"[emit] campos ausentes: {missing}", file=sys.stderr)
 sys.exit(1)
artifact = build_artifact(type, title, app, summary, tags, body, links or [])
 append(artifact)
 print(f"[emit] registrado: {artifact['id'][:8]}… - {title}")