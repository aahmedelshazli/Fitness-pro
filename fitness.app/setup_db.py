from app import app, db, Exercise

with app.app_context():
    db.drop_all()
    db.create_all()
    
    data = [
        Exercise(name="Bench Press", muscle="Chest", location="Gym", video_url="https://www.youtube.com/embed/4Y2ZdHCOXok"),
        Exercise(name="Lat Pulldown", muscle="Back", location="Gym", video_url="https://www.youtube.com/embed/JGeRYiz876Y"),
        Exercise(name="Deadlift", muscle="Back", location="Gym", video_url="https://www.youtube.com/embed/Xs7fExS67x4"),
        Exercise(name="Shoulder Press", muscle="Shoulders", location="Gym", video_url="https://www.youtube.com/embed/qEwK6jnzSss"),
        Exercise(name="Leg Press", muscle="Legs", location="Gym", video_url="https://www.youtube.com/embed/GvE9S8f16S0"),
        Exercise(name="Bicep Curls", muscle="Arms", location="Gym", video_url="https://www.youtube.com/embed/ykJgrbc6mBA"),
        Exercise(name="Triceps Pushdown", muscle="Arms", location="Gym", video_url="https://www.youtube.com/embed/6Fzep104f0s"),
        Exercise(name="Perfect Pushups", muscle="Chest", location="Home", video_url="https://www.youtube.com/embed/yS6S99v4zXU"),
        Exercise(name="Superman Row", muscle="Back", location="Home", video_url="https://www.youtube.com/embed/6CHzY6G_k3E"),
        Exercise(name="Pike Pushups", muscle="Shoulders", location="Home", video_url="https://www.youtube.com/embed/vI_M6WvN7pE"),
        Exercise(name="Air Squats", muscle="Legs", location="Home", video_url="https://www.youtube.com/embed/YaXPRqUwItQ"),
        Exercise(name="Plank", muscle="Core", location="Home", video_url="https://www.youtube.com/embed/pSHjTRCQxIw")
    ]
    
    db.session.add_all(data)
    db.session.commit()
    print("Database Initialized!")