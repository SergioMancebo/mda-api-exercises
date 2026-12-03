from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello_world():
    return {"message": "Hello, students!"}

@app.get("/about")
def about():
    return "¡Bienvenidos a mi primera aplicación FastAPI!"

@app.get("/user/{username}")
def show_user(username: str):
    return f"¡Hola, {username}!"

@app.get("/post/{post_id}")
def show_post(post_id: str):
    return f"No vale la pena enseñar la mierda de publicación de {post_id}"