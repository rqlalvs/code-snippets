switch (profile) {
 case "dev":
 return { …base, summary, links, tags }
 case "pm":
 return { …base, summary, app }
 case "manager":
 return { …base, summary }
}