# Stack profiles

The default profile is `fullstack-react-django`:
- React + TypeScript + Vite frontend
- Django + Django REST Framework backend
- PostgreSQL database through Django ORM
- Redis is optional and enabled only when background jobs or caching are needed
- Docker Compose for local services

Other profiles remain available:
- `fullstack-next-django`
- `frontend-next`
- `backend-django`
- `fullstack-react-fastapi`
- `fullstack-next-nest`

The bootstrap CLI emits starter manifests only. Agents must inspect `PROJECT_CONTEXT.md`, resolve and pin dependency versions, generate lockfiles, implement the application, and add tests before shipping. Never treat a scaffold as production-ready.
