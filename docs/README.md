## Auth MVP Notes
- Endpoints provided by `src/app/routers/auth.py`:
  - POST /auth/login
  - GET /auth/whoami
- Env vars consumed:
  - SECRET_KEY
  - ACCESS_TOKEN_EXPIRE_MINUTES
- Dependencies required (installed by this script):
  - jose[cryptography], passlib[bcrypt], python-multipart
Integrate the router in your FastAPI app:
```python
# in src/app/main.py
from fastapi import FastAPI
from .routers import auth as auth_router

app = FastAPI()
app.include_router(auth_router.router)
````
