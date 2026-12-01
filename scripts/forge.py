#!/usr/bin/env python3
"""Minimal safe project bootstrap CLI. Uses only the Python standard library."""
import argparse, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT / "forge.config.json").read_text(encoding="utf-8"))

DJANGO_REQUIREMENTS = (
    "Django>=5.2,<6.0\n"
    "djangorestframework>=3.15\n"
    "django-cors-headers>=4.7\n"
    "django-filter>=25.1\n"
    "psycopg[binary]>=3.2\n"
    "gunicorn>=23.0\n"
    "whitenoise>=6.9\n"
)
POSTGRES_COMPOSE = """services:
  db:
    image: postgres:17-alpine
    restart: unless-stopped
    environment:
      POSTGRES_DB: app
      POSTGRES_USER: app
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?Set POSTGRES_PASSWORD}
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U app -d app"]
      interval: 5s
      timeout: 3s
      retries: 10
    volumes:
      - postgres_data:/var/lib/postgresql/data
  redis:
    image: redis:7-alpine
    profiles: ["workers"]
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 5s
      timeout: 3s
      retries: 10
volumes:
  postgres_data:
"""

PROFILES = {
    "fullstack-react-django": ["README.generated.md", "frontend/package.json", "frontend/index.html", "backend/requirements.txt", "compose.generated.yaml"],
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
    missing = [item for item in required if item not in text]
    todos = len(re.findall(r"\bTODO\b", text))
    if missing:
        print("Missing sections:", ", ".join(missing))
        return 1
    if todos:
        print(f"Context contains {todos} TODO marker(s). Fill them before treating the brief as complete.")
        return 2
    print("Context structure validated. Review semantic completeness with the product-discovery agent.")
    return 0

def scaffold(profile, output, force):
    if profile not in PROFILES:
        print("Unknown profile. Run: forge.py profiles")
        return 2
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

    is_react = profile in ("fullstack-react-django", "fullstack-react-fastapi")
    is_next = profile in ("fullstack-next-django", "frontend-next", "fullstack-next-nest")
    has_django = profile in ("fullstack-react-django", "fullstack-next-django", "backend-django")
    has_database = profile != "frontend-next"

    frontend_package = {
        "name": project_slug + "-web",
        "private": True,
        "version": "0.1.0",
        "type": "module",
        "scripts": {
            "dev": "vite --host 0.0.0.0" if is_react else "next dev",
            "build": "vite build" if is_react else "next build",
            "preview": "vite preview --host 0.0.0.0" if is_react else "next start",
            "lint": "eslint .",
            "test:e2e": "playwright test"
        },
        "dependencies": {
            "react": "latest",
            "react-dom": "latest"
        },
        "devDependencies": {
            "@vitejs/plugin-react": "latest",
            "vite": "latest",
            "typescript": "latest",
            "eslint": "latest",
            "@playwright/test": "latest"
        } if is_react else {
            "next": "latest",
            "typescript": "latest",
            "eslint": "latest",
            "@playwright/test": "latest"
        }
    }

    generated = {
        "README.generated.md": (
            f"# {project_name}\n\n{project_summary}\n\n"
            f"Profile: `{profile}`\n\n"
            "Generated from PROJECT_CONTEXT.md. This is a starter skeleton, not a complete application. "
            "Review architecture, pin dependencies, generate lockfiles and add tests before deployment.\n"
        ),
        "frontend/package.json": json.dumps(frontend_package, indent=2) if is_react or is_next else "",
        "frontend/index.html": (
            '<!doctype html>\n<html lang="en">\n  <head>\n'
            '    <meta charset="UTF-8" />\n'
            '    <meta name="viewport" content="width=device-width, initial-scale=1.0" />\n'
            f'    <title>{project_name}</title>\n'
            '  </head>\n  <body>\n    <div id="root"></div>\n'
            '    <script type="module" src="/src/main.tsx"></script>\n'
            '  </body>\n</html>\n'
        ) if profile == "fullstack-react-django" else "",
        "backend/requirements.txt": DJANGO_REQUIREMENTS if has_django else "",
        "backend/requirements-fastapi.txt": "fastapi\nuvicorn[standard]\nsqlalchemy\npsycopg[binary]\n" if profile == "fullstack-react-fastapi" else "",
        "backend/package.nest.json": json.dumps({
            "name": project_slug + "-api",
            "scripts": {"start:dev": "nest start --watch"},
            "dependencies": {"@nestjs/common": "latest", "@nestjs/core": "latest", "@nestjs/platform-express": "latest"}
        }, indent=2) if profile == "fullstack-next-nest" else "",
        "compose.generated.yaml": POSTGRES_COMPOSE if has_database else ""
    }

    for rel in PROFILES[profile]:
        content = generated.get(rel, "")
        if not content:
            continue
        dest = output / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists() and not force:
            print("Refusing overwrite:", dest)
            return 3
        dest.write_text(content, encoding="utf-8")

    (output / "PROJECT_CONTEXT.md").write_text(ctx, encoding="utf-8")
    print(f"Scaffolded {project_name} ({profile}) at {output}")
    print("This is a starting skeleton, not a complete application. Review generated dependencies and lockfiles.")
    return 0

def main():
    parser = argparse.ArgumentParser(description="Context-driven project bootstrap")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("validate")
    sub.add_parser("profiles")
    scaffold_parser = sub.add_parser("scaffold")
    scaffold_parser.add_argument("--profile", default=CONFIG["default_profile"])
    scaffold_parser.add_argument("--output", default=CONFIG["output_dir"])
    scaffold_parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    if args.cmd == "validate":
        return validate()
    if args.cmd == "profiles":
        print("\n".join(PROFILES))
        return 0
    return scaffold(args.profile, args.output, args.force)

if __name__ == "__main__":
    sys.exit(main())
