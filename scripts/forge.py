#!/usr/bin/env python3
"""Minimal safe project bootstrap CLI. Uses only the Python standard library."""
import argparse, json, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT / "forge.config.json").read_text(encoding="utf-8"))
PROFILES = {
    "fullstack-next-django": ["README.generated.md", "frontend/package.json", "backend/requirements.txt", "compose.generated.yaml"],
    "frontend-next": ["README.generated.md", "frontend/package.json"],
    "backend-django": ["README.generated.md", "backend/requirements.txt", "compose.generated.yaml"],
    "fullstack-react-fastapi": ["README.generated.md", "frontend/package.json", "backend/requirements-fastapi.txt", "compose.generated.yaml"],
    "fullstack-next-nest": ["README.generated.md", "frontend/package.json", "backend/package.nest.json", "compose.generated.yaml"],
}
def context_text():
    return (ROOT / CONFIG["project_context"]).read_text(encoding="utf-8")
def validate():
    text = context_text()
    required = ["Project name:", "Slug (lowercase-kebab-case):", "One-line summary:", "Problem being solved:", "Must-have (MVP)", "Deployment target:"]
    missing = [x for x in required if x not in text]
    todos = len(re.findall(r"\bTODO\b", text))
    if missing:
        print("Missing sections:", ", ".join(missing)); return 1
    if todos:
        print(f"Context contains {todos} TODO marker(s). Fill them before treating the brief as complete.")
        return 2
    print("Context structure validated. Review semantic completeness with the product-discovery agent.")
    return 0
def scaffold(profile, output, force):
    if profile not in PROFILES:
        print("Unknown profile. Run: forge.py profiles"); return 2
    output = Path(output).resolve()
    if output.exists() and any(output.iterdir()) and not force:
        print(f"Refusing to overwrite non-empty directory: {output}\nUse --force only after backing up your files.")
        return 3
    output.mkdir(parents=True, exist_ok=True)
    ctx = context_text()
    slug = re.search(r"Slug \(lowercase-kebab-case\):\s*(.+)", ctx)
    name = re.search(r"Project name:\s*(.+)", ctx)
    summary = re.search(r"One-line summary:\s*(.+)", ctx)
    project_slug = slug.group(1).strip() if slug else "new-project"
    project_name = name.group(1).strip() if name else "New Project"
    project_summary = summary.group(1).strip() if summary else "Generated project"
    generated = {
      "README.generated.md": f"# {project_name}\n\n{project_summary}\n\nProfile: `{profile}`\n\nGenerated from PROJECT_CONTEXT.md. Review and adapt before deployment.\n",
      "frontend/package.json": json.dumps({"name":project_slug+"-web","private":True,"scripts":{"dev":"next dev","build":"next build","lint":"next lint","test:e2e":"playwright test"},"dependencies":{"next":"latest","react":"latest","react-dom":"latest"},"devDependencies":{"typescript":"latest","@playwright/test":"latest"}}, indent=2) if profile in ("fullstack-next-django","frontend-next","fullstack-next-nest") else "",
      "backend/requirements.txt": "Django>=5.2,<6.0\ndjangorestframework>=3.15\npsycopg[binary]>=3.2\n" if profile in ("fullstack-next-django","backend-django") else "",
      "backend/requirements-fastapi.txt": "fastapi\nuvicorn[standard]\nsqlalchemy\npsycopg[binary]\n" if profile=="fullstack-react-fastapi" else "",
      "backend/package.nest.json": json.dumps({"name":project_slug+"-api","scripts":{"start:dev":"nest start --watch"},"dependencies":{"@nestjs/common":"latest","@nestjs/core":"latest","@nestjs/platform-express":"latest"}}, indent=2) if profile=="fullstack-next-nest" else "",
      "compose.generated.yaml": "services:\n  db:\n    image: postgres:17-alpine\n    environment:\n      POSTGRES_DB: app\n      POSTGRES_USER: app\n      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?Set POSTGRES_PASSWORD}\n    healthcheck:\n      test: [\"CMD-SHELL\", \"pg_isready -U app -d app\"]\n      interval: 5s\n      timeout: 3s\n      retries: 10\n    volumes:\n      - postgres_data:/var/lib/postgresql/data\nvolumes:\n  postgres_data:\n" if profile in ("fullstack-next-django","backend-django","fullstack-react-fastapi","fullstack-next-nest") else ""
    }
    for rel in PROFILES[profile]:
        content = generated.get(rel, "")
        if not content: continue
        dest = output / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists() and not force:
            print("Refusing overwrite:", dest); return 3
        dest.write_text(content, encoding="utf-8")
    (output/"PROJECT_CONTEXT.md").write_text(ctx, encoding="utf-8")
    print(f"Scaffolded {project_name} ({profile}) at {output}")
    print("This is a starting skeleton, not a complete application. Review generated dependencies and lockfiles.")
    return 0
def main():
    p=argparse.ArgumentParser(description="Context-driven project bootstrap")
    sub=p.add_subparsers(dest="cmd",required=True)
    sub.add_parser("validate")
    sub.add_parser("profiles")
    s=sub.add_parser("scaffold"); s.add_argument("--profile",default=CONFIG["default_profile"]); s.add_argument("--output",default=CONFIG["output_dir"]); s.add_argument("--force",action="store_true")
    a=p.parse_args()
    if a.cmd=="validate": return validate()
    if a.cmd=="profiles":
        print("\n".join(PROFILES)); return 0
    return scaffold(a.profile,a.output,a.force)
if __name__=="__main__": sys.exit(main())
