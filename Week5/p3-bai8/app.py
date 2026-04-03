from flask import Flask
from celery import Celery

app = Flask(__name__)

celery = Celery(
    app.name,
    broker="redis://redis:6379/0"
)

@celery.task
def add(x, y):
    return x + y

@app.route("/")
def home():
    task = add.delay(5, 7)
    return f"Task sent! ID: {task.id}"

app.run(host="0.0.0.0", port=8000)