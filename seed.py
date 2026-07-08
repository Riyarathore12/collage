from app import app, db, Student, Driver, Slot
from werkzeug.security import generate_password_hash

def seed_data():
    with app.app_context():
        # Clear existing data to avoid conflicts
        db.drop_all()
        db.create_all()

        # 1. Student create karein (Yahan 'id' automatic banta hai)
        student1 = Student(
            name="Riya Rathore",
            email="riya@gmail.com",
            password=generate_password_hash("1234"),
            phone_number="9876543210",
            home_lat=21.2514,
            home_lng=81.6296,
            route="Route A",
            stop="Main Gate"
        )

        # 2. Driver create karein
        driver1 = Driver(
            name="Driver Ram",
            email="driver@gmail.com",
            password=generate_password_hash("driver123"),
            van_number="CG-04-1234",
            phone_number="9998887776"
        )

        # 3. Kuch default Slots bhi add kar dete hain (Polls ke liye)
        slot1 = Slot(name="Morning Shift", start_time="08:00 AM", end_time="09:00 AM")
        slot2 = Slot(name="Afternoon Shift", start_time="04:00 PM", end_time="05:00 PM")

        db.session.add_all([student1, driver1, slot1, slot2])
        db.session.commit()
        
        print("✅ Database Seeded Successfully!")
        print("Student Login: riya@gmail.com | 1234")
        print("Driver Login: driver@gmail.com | driver123")

if __name__ == "__main__":
    seed_data()