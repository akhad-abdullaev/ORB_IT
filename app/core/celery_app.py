from celery import Celery
from datetime import datetime, timedelta
from database import SessionLocal
from app.models.user import User
from celery.schedules import crontab



celery = Celery(
    "tasks",
    broker="redis://redis:6379/0",  
    backend="redis://redis:6379/0",
)

@celery.task
def delete_unverified_users():
    """Delete users who are not verified and older than 2 days."""
    db = SessionLocal()
    two_days_ago = datetime.utcnow() - timedelta(days=2)

    unverified_users = (
        db.query(User)
        .filter(User.is_verified == False, User.created_at < two_days_ago)
        .all()
    )

    for user in unverified_users:
        db.delete(user)
    db.commit()
    db.close()
    print(f"✅ Deleted {len(unverified_users)} unverified users.")



celery.conf.timezone = "Asia/Tashkent"
celery.conf.beat_schedule = {
    "delete-unverified-users-daily": {
        "task": "app.core.celery_app.delete_unverified_users",
        "schedule": crontab(hour=0, minute=0), 
    },
}



