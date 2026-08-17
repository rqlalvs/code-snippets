const SOURCES = {
 investigation: () => loadCatalog("investigation"),
 deploy: () => loadCatalog("deploy"),
 decision: () => loadCatalog("decision"),
 spec: () => loadMarkdownFiles(SPECS_PATH),
 postmortem: () => loadMarkdownFiles(PM_PATH),
}