#!/usr/bin/env python3
"""Safe, context-driven project bootstrap CLI (Python standard library only)."""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT / "forge.config.json").read_text(encoding="utf-8"))

DJANGO_PYPROJECT = """[project]
name = "__SLUG__-api"
version = "0.1.0"
description = "__SUMMARY__"
requires-python = ">=3.12"
dependencies = [
  "Django>=5.2,<6.0",
  "djangorestframework>=3.15",
  "django-cors-headers>=4.7",
  "django-filter>=25.1",
  "drf-spectacular>=0.28",
  "psycopg[binary]>=3.2",
  "gunicorn>=23.0",
  "whitenoise>=6.9",
  "dj-database-url>=2.3",
]

[dependency-groups]
dev = [
  "pytest>=8.3",
  "pytest-django>=4.9",
  "pytest-cov>=6.0",
  "ruff>=0.9",
]

[tool.pytest.ini_options]
DJANGO_SETTINGS_MODULE = "config.settings"
python_files = ["test_*.py", "*_tests.py", "tests.py"]
addopts = "-ra"

[tool.ruff]
line-length = 100
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B"]
"""

DJANGO_SETTINGS = """from pathlib import Path
import os
import dj_database_url

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "unsafe-local-development-key-change-me")
DEBUG = os.getenv("DJANGO_DEBUG", "false").lower() == "true"
ALLOWED_HOSTS = [host.strip() for host in os.getenv("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1,api").split(",")]

INSTALLED_APPS = [
    "django.contrib.admin", "django.contrib.auth", "django.contrib.contenttypes",
    "django.contrib.sessions", "django.contrib.messages", "django.contrib.staticfiles",
    "rest_framework", "drf_spectacular", "corsheaders",
]
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware", "whitenoise.middleware.WhiteNoiseMiddleware",
    "corsheaders.middleware.CorsMiddleware", "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware", "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]
ROOT_URLCONF = "config.urls"
TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates", "DIRS": [],
    "APP_DIRS": True, "OPTIONS": {"context_processors": [
        "django.template.context_processors.request", "django.contrib.auth.context_processors.auth",
        "django.contrib.messages.context_processors.messages",
    ]},
}]
WSGI_APPLICATION = "config.wsgi.application"
DATABASES = {"default": dj_database_url.config(default=os.getenv(
    "DATABASE_URL", "postgresql://app:app@db:5432/app"), conn_max_age=600)}
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]
LANGUAGE_CODE = "en-us"
TIME_ZONE = os.getenv("TZ", "UTC")
USE_I18N = True
USE_TZ = True
STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
REST_FRAMEWORK = {"DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema"}
SPECTACULAR_SETTINGS = {"TITLE": "__PROJECT_NAME__ API", "VERSION": "1.0.0"}
CORS_ALLOWED_ORIGINS = [origin.strip() for origin in os.getenv(
    "CORS_ALLOWED_ORIGINS", "http://localhost:5173").split(",") if origin.strip()]
"""

def context_text():
    return (ROOT / CONFIG["project_context"]).read_text(encoding="utf-8")

def validate():
    text = context_text()
    required = ["Project name:", "Slug (lowercase-kebab-case):", "One-line summary:",
                "Problem being solved:", "Must-have (MVP)", "Deployment target:"]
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
    def field(label, fallback):
        match = re.search(rf"^{re.escape(label)}\s*(.+)$", ctx, re.MULTILINE)
        value = match.group(1).strip() if match else fallback
        return fallback if value == "TODO" else value
    project_slug = field("Slug (lowercase-kebab-case):", "new-project")
    project_name = field("Project name:", "New Project")
    project_summary = field("One-line summary:", "Generated project")

    is_react = profile in ("fullstack-react-django", "fullstack-react-fastapi")
    is_next = profile in ("fullstack-next-django", "frontend-next", "fullstack-next-nest")
    has_django = profile in ("fullstack-react-django", "fullstack-next-django", "backend-django")
    has_python = has_django or profile == "fullstack-react-fastapi"
    has_database = profile != "frontend-next"

    files = {
        "README.generated.md": (
            f"# {project_name}\n\n{project_summary}\n\nProfile: `{profile}`\n\n"
            "Starter scaffold only. Review configuration, create tests and validate all workflows before deployment.\n"
        ),
        "PROJECT_CONTEXT.md": ctx,
        "compose.yaml": compose_text(has_django, is_react, has_database),
        ".env.example": env_text(has_django, has_database),
        "frontend/package.json": json.dumps({
            "name": project_slug + "-web", "private": True, "version": "0.1.0",
            "type": "module",
            "scripts": ({"dev": "vite --host 0.0.0.0", "build": "tsc -b && vite build",
                         "preview": "vite preview --host 0.0.0.0", "lint": "tsc -b --pretty false",
                         "test": "vitest run", "test:e2e": "playwright test"}
                        if is_react else {"dev": "next dev", "build": "next build",
                         "start": "next start", "lint": "eslint .", "test:e2e": "playwright test"}),
            "dependencies": {"react": "latest", "react-dom": "latest"} if is_react else
                            ({"next": "latest", "react": "latest", "react-dom": "latest"} if is_next else {}),
            "devDependencies": ({"@vitejs/plugin-react": "latest", "vite": "latest",
                "typescript": "latest", "@types/react": "latest", "@types/react-dom": "latest", "vitest": "latest",
                "@testing-library/react": "latest", "@testing-library/jest-dom": "latest",
                "@playwright/test": "latest"} if is_react else
                ({"typescript": "latest", "eslint": "latest", "@playwright/test": "latest"} if is_next else {}))
        }, indent=2) + "\n" if (is_react or is_next) else None,
        "frontend/tsconfig.json": (
            '{"files": [], "references": [{"path": "./tsconfig.app.json"}, {"path": "./tsconfig.node.json"}]}\\n'
        ) if profile == "fullstack-react-django" else None,
        "frontend/tsconfig.app.json": (
            '{"compilerOptions": {"tsBuildInfoFile": "./node_modules/.tmp/tsconfig.app.tsbuildinfo", '
            '"target": "ES2022", "useDefineForClassFields": true, "lib": ["ES2022", "DOM", "DOM.Iterable"], '
            '"module": "ESNext", "skipLibCheck": true, "moduleResolution": "bundler", '
            '"allowImportingTsExtensions": true, "verbatimModuleSyntax": true, "moduleDetection": "force", '
            '"noEmit": true, "jsx": "react-jsx", "strict": true}, "include": ["src"]}\\n'
        ) if profile == "fullstack-react-django" else None,
        "frontend/tsconfig.node.json": (
            '{"compilerOptions": {"tsBuildInfoFile": "./node_modules/.tmp/tsconfig.node.tsbuildinfo", '
            '"target": "ES2023", "lib": ["ES2023"], "module": "ESNext", "skipLibCheck": true, '
            '"moduleResolution": "bundler", "allowImportingTsExtensions": true, '
            '"verbatimModuleSyntax": true, "moduleDetection": "force", "noEmit": true, '
            '"strict": true}, "include": ["vite.config.ts"]}\\n'
        ) if profile == "fullstack-react-django" else None,
        "frontend/vite.config.ts": (
            'import { defineConfig } from "vite";\\nimport react from "@vitejs/plugin-react";\\n'
            'export default defineConfig({ plugins: [react()] });\\n'
        ) if profile == "fullstack-react-django" else None,
        "frontend/src/smoke.test.ts": (
            'import { describe, expect, it } from "vitest";\\n'
            'describe("starter frontend", () => { it("runs its test harness", () => { expect(true).toBe(true); }); });\\n'
        ) if profile == "fullstack-react-django" else None,
        "frontend/index.html": (
            '<!doctype html>\n<html lang="en"><head><meta charset="UTF-8" />'
            '<meta name="viewport" content="width=device-width, initial-scale=1.0" />'
            f'<title>{project_name}</title></head><body><div id="root"></div>'
            '<script type="module" src="/src/main.tsx"></script></body></html>\n'
        ) if profile == "fullstack-react-django" else None,
        "frontend/src/main.tsx": (
            'import React from "react";\nimport { createRoot } from "react-dom/client";\n'
            'import "./style.css";\n'
            'function App() { return <main><h1>' + project_name +
            '</h1><p>Frontend scaffold is ready. Start building your product.</p></main>; }\n'
            'createRoot(document.getElementById("root")!).render(<React.StrictMode><App /></React.StrictMode>);\n'
        ) if profile == "fullstack-react-django" else None,
        "frontend/src/style.css": "body { margin: 0; font-family: system-ui, sans-serif; }\n" if profile == "fullstack-react-django" else None,
        "frontend/Dockerfile": (
            "FROM node:22-alpine AS build\nWORKDIR /app\nCOPY package*.json ./\n"
            "RUN npm ci\nCOPY . .\nRUN npm run build\n"
            "FROM nginx:1.27-alpine AS runtime\nCOPY --from=build /app/dist /usr/share/nginx/html\n"
            "EXPOSE 80\n"
        ) if is_react else None,
        "backend/pyproject.toml": (
            DJANGO_PYPROJECT.replace("__SLUG__", project_slug).replace("__SUMMARY__", project_summary.replace('"', '\\"'))
            if has_django else (
                '[project]\nname = "' + project_slug + '-api"\nversion = "0.1.0"\n'
                'requires-python = ">=3.12"\ndependencies = ["fastapi>=0.115", '
                '"uvicorn[standard]>=0.34", "sqlalchemy>=2.0", "psycopg[binary]>=3.2"]\n\n'
                '[dependency-groups]\ndev = ["pytest>=8.3", "ruff>=0.9"]\n'
            ) if profile == "fullstack-react-fastapi" else None
        ),
        "backend/config/__init__.py": "" if has_django else None,
        "backend/tests/__init__.py": "" if has_django else None,
        "backend/tests/test_smoke.py": (
            'def test_backend_test_harness_is_ready():\\n    assert True\\n'
        ) if has_django else None,
        "backend/config/settings.py": DJANGO_SETTINGS.replace("__PROJECT_NAME__", project_name) if has_django else None,
        "backend/config/urls.py": (
            'from django.contrib import admin\nfrom django.urls import path\n'
            'from rest_framework.routers import DefaultRouter\n'
            'from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView\n'
            'urlpatterns = [path("admin/", admin.site.urls), path("api/schema/", SpectacularAPIView.as_view(), name="schema"), '
            'path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui")]\n'
        ) if has_django else None,
        "backend/config/wsgi.py": (
            'import os\nfrom django.core.wsgi import get_wsgi_application\n'
            'os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")\n'
            'application = get_wsgi_application()\n'
        ) if has_django else None,
        "backend/manage.py": (
            '#!/usr/bin/env python\nimport os\nimport sys\nfrom django.core.management import execute_from_command_line\n'
            'os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")\n'
            'execute_from_command_line(sys.argv)\n'
        ) if has_django else None,
        "backend/Dockerfile": (
            "FROM ghcr.io/astral-sh/uv:0.6.14 AS uv\nFROM python:3.12-slim\n"
            "COPY --from=uv /uv /uvx /bin/\nENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1\n"
            "WORKDIR /app\nCOPY pyproject.toml uv.lock ./\n"
            "RUN if [ -f uv.lock ]; then uv sync --frozen --no-dev; else uv sync --no-dev; fi\n"
            "COPY . .\nEXPOSE 8000\nCMD [\"uv\", \"run\", \"--no-sync\", \"gunicorn\", \"config.wsgi:application\", \"--bind\", \"0.0.0.0:8000\"]\n"
        ) if has_django else None,
    }
    for rel, content in files.items():
        if content is None:
            continue
        dest = output / rel
        if dest.exists() and not force:
            print("Refusing overwrite:", dest)
            return 3
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(content, encoding="utf-8")
    print(f"Scaffolded {project_name} ({profile}) at {output}")
    print("Python profiles use uv. Run 'uv lock' in backend/ and commit backend/uv.lock before CI or release.")
    print("This is a starter scaffold, not a complete or production-ready application.")
    return 0

def compose_text(has_backend, has_frontend, has_database):
    services = []
    if has_database:
        services.append('''  db:
    image: postgres:17-alpine
    restart: unless-stopped
    environment:
      POSTGRES_DB: ${POSTGRES_DB:-app}
      POSTGRES_USER: ${POSTGRES_USER:-app}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?Set POSTGRES_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${POSTGRES_USER:-app} -d ${POSTGRES_DB:-app}"]
      interval: 5s
      timeout: 3s
      retries: 12''')
    if has_backend:
        services.append('''  api:
    build: ./backend
    env_file: .env
    depends_on:
      db:
        condition: service_healthy
    ports: ["8000:8000"]''')
    if has_frontend:
        services.append('''  web:
    build: ./frontend
    ports: ["5173:80"]''')
    return "services:\n" + "\n".join(services) + "\n" + ("volumes:\n  postgres_data:\n" if has_database else "")

def env_text(has_backend, has_database):
    lines = ["APP_ENV=development"]
    if has_database:
        lines += ["POSTGRES_DB=app", "POSTGRES_USER=app", "POSTGRES_PASSWORD=change-me-local-only",
                  "DATABASE_URL=postgresql://app:change-me-local-only@db:5432/app"]
    if has_backend:
        lines += ["DJANGO_SECRET_KEY=replace-with-a-long-random-secret", "DJANGO_DEBUG=true",
                  "DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1,api",
                  "CORS_ALLOWED_ORIGINS=http://localhost:5173"]
    return "# Local development only. Never commit real secrets.\n" + "\n".join(lines) + "\n"

PROFILES = {
    "fullstack-react-django": ["React + Vite", "Django + DRF + uv", "PostgreSQL"],
    "fullstack-next-django": ["Next.js", "Django + DRF + uv", "PostgreSQL"],
    "frontend-next": ["Next.js", "None", "External API"],
    "backend-django": ["Optional", "Django + DRF + uv", "PostgreSQL"],
    "fullstack-react-fastapi": ["React + Vite", "FastAPI + uv", "PostgreSQL"],
    "fullstack-next-nest": ["Next.js", "NestJS", "PostgreSQL"],
}

def main():
    parser = argparse.ArgumentParser(description="Context-driven project bootstrap")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("validate")
    sub.add_parser("profiles")
    p = sub.add_parser("scaffold")
    p.add_argument("--profile", default=CONFIG["default_profile"])
    p.add_argument("--output", default=CONFIG["output_dir"])
    p.add_argument("--force", action="store_true")
    args = parser.parse_args()
    if args.cmd == "validate":
        return validate()
    if args.cmd == "profiles":
        for key, value in PROFILES.items():
            print(f"{key}: {value[0]} | {value[1]} | {value[2]}")
        return 0
    return scaffold(args.profile, args.output, args.force)

if __name__ == "__main__":
    sys.exit(main())
