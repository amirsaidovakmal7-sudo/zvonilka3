from pathlib import Path

from fastapi import FastAPI, Request, Depends, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates


from database import Base, engine
from api.user_api.main import user_router
from api.contact_api.main import contact_router
from api.chat_api.main import chat_router
from api.message_api.main import message_router
from websocket.chat_ws import ws_router
from database.user_s import get_user_by_nickname_db, verify_password, create_user_db

from deps import create_access_token, get_current_user
from fastapi.security import OAuth2PasswordRequestForm
from api.schemas import TokenSchema, UserSchema



from fastapi import FastAPI, Request, Depends, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates



app = FastAPI(docs_url='/docs')
Base.metadata.create_all(engine)

app.include_router(user_router)
app.include_router(contact_router)
app.include_router(chat_router)
app.include_router(message_router)
app.include_router(ws_router)
Base.metadata.create_all(engine)

templates = Jinja2Templates(directory="templates")
app.mount("/images", StaticFiles(directory="database/images"), name="images")
IMAGE_STORAGE = Path("database/images")

@app.post("/token", response_model=TokenSchema)
async def login(form: OAuth2PasswordRequestForm = Depends()):
    user = get_user_by_nickname_db(form.username)

    if not user or not verify_password(form.password, user.password):
        return "Неправильный пароль"

    access_token = await create_access_token(data={"sub": user.username})

    return {"access_token": access_token,
            "token_type": "bearer"}


@app.get("/user/me")
async def get_user(user: UserSchema = Depends(get_current_user)):
    return user


@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse(request, name="login.html")

@app.post("/login", response_class=HTMLResponse)
async def login_form(username: str = Form(...),
                     password: str = Form(...)):
    user = get_user_by_nickname_db(username)
    if not user or not verify_password(password, user.password):
        return "Неправильный пароль"

    token = await create_access_token(data={"sub": username})

    response = RedirectResponse(url="/", status_code=303)
    response.set_cookie(
        key="access_token",
        value=f"Bearer {token}",
        httponly=True,
        samesite='lax',
        max_age=30
    )
    print(response)
    return response



@app.get("/register", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse(request, name="register.html")

@app.post('/register', response_class=HTMLResponse)
async def register_form(username: str = Form(...),
                        email: str = Form(...),
                        password: str = Form(...),
                        name: str = Form(...),
                        birthday: str = Form(...)):
    create_user_db(username, email, password, name, birthday)
    user = get_user_by_nickname_db(username)
    if not user:
        return 'Этот ник нейм уже занят'

    token = await create_access_token(data={"sub": username})


    response = RedirectResponse(url="/", status_code=303)
    response.set_cookie(
        key="access_token",
        value=f"Bearer {token}",
        httponly=True,
        samesite='lax',
        max_age=30
    )
    print(response)
    return response


@app.post('/logout')
async def logout():
    response = RedirectResponse(url="/login", status_code=303)
    response.delete_cookie("access_token")
    return response
