from celery import Celery

app = Celery(
    "healthagent",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)

# Optional: أي إعدادات عامة للCelery
app.conf.update(
    result_expires=3600,  # ثواني انتهاء النتائج
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
)
