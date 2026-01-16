# seed_data.py
"""
Seed the database with initial test data
"""
from app import create_app, db
from app.models.admin import Admin
from app.models.trainer import Trainer
from app.models.member import Member
from app.models.plan import Plan
from app.models.subscriptions import Subscription
from app.models.classSession import ClassSession
from app.models.enrollment import Enrollment
from app.models.payment import Payment
from app.models.checkIn import CheckIn
from app.models.workout_plan import WorkoutPlan
from app.models.workout_item import WorkoutItem
from datetime import datetime, timedelta, timezone


def seed_database():
    """Populate database with initial data"""
    app = create_app('development')

    with app.app_context():
        print(" Starting database seeding...\n")

        # Drop and create all tables
        print("  Dropping all tables...")
        db.drop_all()

        print("  Creating all tables...")
        db.create_all()

        print(" Seeding data...\n")

        # ============= 1. Create Admins =============
        print(" Creating admins...")
        admin1 = Admin(
            full_name="Super Admin",
            email="admin@fittrack.com",
            phone="0501111111",
            id_number="111111111",
            role="super_admin"
        )
        admin1.set_password("Admin123!")

        admin2 = Admin(
            full_name="Reception Staff",
            email="reception@fittrack.com",
            phone="0502222222",
            id_number="222222222",
            role="receptionist"
        )
        admin2.set_password("Reception123!")

        db.session.add(admin1)
        db.session.add(admin2)
        db.session.commit()
        print(f" Created {Admin.query.count()} admins")

        # ============= 2. Create Trainers =============
        print(" Creating trainers...")
        trainer1 = Trainer(
            full_name="Sara Ahmed",
            email="sara@fittrack.com",
            phone="0503333333",
            id_number="333333333",
            specialization="Yoga & Pilates",
            certification="Certified Yoga Instructor - RYT 200",
            hourly_rate=80.0,
            is_active=True
        )
        trainer1.set_password("Trainer123!")

        trainer2 = Trainer(
            full_name="Mohammed Ali",
            email="mohammed@fittrack.com",
            phone="0504444444",
            id_number="444444444",
            specialization="Weight Training & Bodybuilding",
            certification="ISSA Certified Personal Trainer",
            hourly_rate=100.0,
            is_active=True
        )
        trainer2.set_password("Trainer123!")

        trainer3 = Trainer(
            full_name="Layla Hassan",
            email="layla@fittrack.com",
            phone="0505555555",
            id_number="555555555",
            specialization="CrossFit & HIIT",
            certification="CrossFit Level 2 Trainer",
            hourly_rate=90.0,
            is_active=True
        )
        trainer3.set_password("Trainer123!")

        db.session.add(trainer1)
        db.session.add(trainer2)
        db.session.add(trainer3)
        db.session.commit()
        print(f" Created {Trainer.query.count()} trainers")

        # ============= 3. Create Members =============
        print(" Creating members...")
        member1 = Member(
            full_name="Ahmed Hassan",
            email="ahmed@example.com",
            phone="0506666666",
            id_number="666666666",
            status="active",
            membership_start=datetime.now(timezone.utc)
        )
        member1.set_password("Member123!")

        member2 = Member(
            full_name="Fatima Ali",
            email="fatima@example.com",
            phone="0507777777",
            id_number="777777777",
            status="active",
            membership_start=datetime.now(timezone.utc)
        )
        member2.set_password("Member123!")

        member3 = Member(
            full_name="Omar Khalil",
            email="omar@example.com",
            phone="0508888888",
            id_number="888888888",
            status="pending",
            membership_start=None
        )
        member3.set_password("Member123!")

        member4 = Member(
            full_name="Noor Ibrahim",
            email="noor@example.com",
            phone="0509999999",
            id_number="999999999",
            status="active",
            membership_start=datetime.now(timezone.utc)- timedelta(days=60)
        )
        member4.set_password("Member123!")

        member5 = Member(
            full_name="Khaled Salem",
            email="khaled@example.com",
            phone="0500000000",
            id_number="000000000",
            status="frozen",
            membership_start=datetime.now(timezone.utc) - timedelta(days=30)
        )
        member5.set_password("Member123!")

        db.session.add_all([member1, member2, member3, member4, member5])
        db.session.commit()
        print(f" Created {Member.query.count()} members")

        # ============= 4. Create Plans =============
        print("Creating plans...")
        plan1 = Plan(
            name="Monthly Unlimited",
            type="monthly",
            price=299.0,
            valid_days=30,
            max_entries=None
        )

        plan2 = Plan(
            name="3-Month Unlimited",
            type="monthly",
            price=799.0,
            valid_days=90,
            max_entries=None
        )

        plan3 = Plan(
            name="10 Sessions Pass",
            type="punch_card",
            price=250.0,
            valid_days=60,
            max_entries=10
        )

        plan4 = Plan(
            name="20 Sessions Pass",
            type="punch_card",
            price=450.0,
            valid_days=90,
            max_entries=20
        )

        plan5 = Plan(
            name="5 PT Sessions",
            type="pt_package",
            price=500.0,
            valid_days=90,
            max_entries=5
        )

        plan6 = Plan(
            name="10 PT Sessions",
            type="pt_package",
            price=900.0,
            valid_days=180,
            max_entries=10
        )

        db.session.add_all([plan1, plan2, plan3, plan4, plan5, plan6])
        db.session.commit()
        print(f"Created {Plan.query.count()} plans")

        # ============= 5. Create Subscriptions =============
        print("Creating subscriptions...")
        now = datetime.now(timezone.utc)

        sub1 = Subscription(
            member_id=member1.id,
            plan_id=plan1.id,
            status="active",
            start_date=now,
            end_date=now + timedelta(days=30),
            remaining_entries=None
        )

        sub2 = Subscription(
            member_id=member2.id,
            plan_id=plan3.id,
            status="active",
            start_date=now,
            end_date=now + timedelta(days=60),
            remaining_entries=10
        )

        sub3 = Subscription(
            member_id=member4.id,
            plan_id=plan2.id,
            status="active",
            start_date=now - timedelta(days=30),
            end_date=now + timedelta(days=60),
            remaining_entries=None
        )

        sub4 = Subscription(
            member_id=member5.id,
            plan_id=plan1.id,
            status="frozen",
            start_date=now - timedelta(days=15),
            end_date=now + timedelta(days=15),
            remaining_entries=None,
            frozen_until=now + timedelta(days=7)
        )

        db.session.add_all([sub1, sub2, sub3, sub4])
        db.session.commit()
        print(f" Created {Subscription.query.count()} subscriptions")

        # ============= 6. Create Payments =============
        print("Creating payments...")
        payment1 = Payment(
            subscription_id=sub1.id,
            amount=299.0,
            status="paid",
            paid_at=now,
            reference="CASH-001"
        )

        payment2 = Payment(
            subscription_id=sub2.id,
            amount=250.0,
            status="paid",
            paid_at=now,
            reference="CARD-002"
        )

        payment3 = Payment(
            subscription_id=sub3.id,
            amount=799.0,
            status="paid",
            paid_at=now - timedelta(days=30),
            reference="CASH-003"
        )

        payment4 = Payment(
            subscription_id=sub4.id,
            amount=299.0,
            status="pending",
            paid_at=None,
            reference=None
        )

        db.session.add_all([payment1, payment2, payment3, payment4])
        db.session.commit()
        print(f" Created {Payment.query.count()} payments")

        # ============= 7. Create Class Sessions =============
        print("Creating class sessions...")
        class1 = ClassSession(
            title="Morning Yoga Flow",
            starts_at=now + timedelta(days=1, hours=8),
            capacity=15,
            trainer_id=trainer1.id,
            status="scheduled"
        )

        class2 = ClassSession(
            title="Strength & Conditioning",
            starts_at=now + timedelta(days=1, hours=18),
            capacity=10,
            trainer_id=trainer2.id,
            status="scheduled"
        )

        class3 = ClassSession(
            title="HIIT Bootcamp",
            starts_at=now + timedelta(days=2, hours=17),
            capacity=20,
            trainer_id=trainer3.id,
            status="scheduled"
        )

        class4 = ClassSession(
            title="Weekend Yoga",
            starts_at=now + timedelta(days=5, hours=10),
            capacity=15,
            trainer_id=trainer1.id,
            status="scheduled"
        )

        class5 = ClassSession(
            title="CrossFit WOD",
            starts_at=now + timedelta(days=3, hours=19),
            capacity=12,
            trainer_id=trainer3.id,
            status="scheduled"
        )

        db.session.add_all([class1, class2, class3, class4, class5])
        db.session.commit()
        print(f" Created {ClassSession.query.count()} class sessions")

        # ============= 8. Create Enrollments =============
        print("Creating enrollments...")
        enroll1 = Enrollment(
            class_session_id=class1.id,
            member_id=member1.id,
            status="enrolled",
            created_at=now
        )

        enroll2 = Enrollment(
            class_session_id=class1.id,
            member_id=member2.id,
            status="enrolled",
            created_at=now
        )

        enroll3 = Enrollment(
            class_session_id=class2.id,
            member_id=member1.id,
            status="enrolled",
            created_at=now
        )

        enroll4 = Enrollment(
            class_session_id=class3.id,
            member_id=member2.id,
            status="enrolled",
            created_at=now
        )

        db.session.add_all([enroll1, enroll2, enroll3, enroll4])
        db.session.commit()
        print(f" Created {Enrollment.query.count()} enrollments")

        # ============= 9. Create Check-ins =============
        print("Creating check-ins...")
        checkin1 = CheckIn(
            member_id=member1.id,
            result="approved",
            reason=None,
            created_at=now - timedelta(days=2)
        )

        checkin2 = CheckIn(
            member_id=member1.id,
            result="approved",
            reason=None,
            created_at=now - timedelta(days=1)
        )

        checkin3 = CheckIn(
            member_id=member2.id,
            result="approved",
            reason=None,
            created_at=now - timedelta(days=1)
        )

        checkin4 = CheckIn(
            member_id=member3.id,
            result="rejected",
            reason="No active subscription",
            created_at=now
        )

        db.session.add_all([checkin1, checkin2, checkin3, checkin4])
        db.session.commit()
        print(f"Created {CheckIn.query.count()} check-ins")

        # ============= 10. Create Workout Plans =============
        print("Creating workout plans...")
        workout1 = WorkoutPlan(
            member_id=member1.id,
            trainer_id=trainer2.id,
            title="Beginner Strength Program",
            is_active=True,
            created_at=now - timedelta(days=7)
        )
        db.session.add(workout1)
        db.session.flush()

        # Workout items for plan 1
        item1_1 = WorkoutItem(
            plan_id=workout1.id,
            exercise_name="Barbell Squat",
            sets=3,
            reps=10,
            target_weight=40.0,
            notes="Focus on form"
        )
        item1_2 = WorkoutItem(
            plan_id=workout1.id,
            exercise_name="Bench Press",
            sets=3,
            reps=8,
            target_weight=30.0,
            notes="Control the descent"
        )
        item1_3 = WorkoutItem(
            plan_id=workout1.id,
            exercise_name="Deadlift",
            sets=3,
            reps=8,
            target_weight=50.0,
            notes="Keep back straight"
        )

        workout2 = WorkoutPlan(
            member_id=member2.id,
            trainer_id=trainer1.id,
            title="Yoga Flow Sequence",
            is_active=True,
            created_at=now - timedelta(days=3)
        )
        db.session.add(workout2)
        db.session.flush()

        # Workout items for plan 2
        item2_1 = WorkoutItem(
            plan_id=workout2.id,
            exercise_name="Sun Salutation A",
            sets=5,
            reps=1,
            target_weight=None,
            notes="Hold each pose for 5 breaths"
        )
        item2_2 = WorkoutItem(
            plan_id=workout2.id,
            exercise_name="Warrior Sequence",
            sets=3,
            reps=1,
            target_weight=None,
            notes="Both sides"
        )

        db.session.add_all([item1_1, item1_2, item1_3, item2_1, item2_2])
        db.session.commit()
        print(f"    Created {WorkoutPlan.query.count()} workout plans")
        print(f"    Created {WorkoutItem.query.count()} workout items")

        # ============= Summary =============
        print("\n" + "=" * 50)
        print(" Database seeded successfully!")
        print("=" * 50)
        print("\n Summary:")
        print(f"Admins: {Admin.query.count()}")
        print(f"Trainers: {Trainer.query.count()}")
        print(f"Members: {Member.query.count()}")
        print(f"Plans: {Plan.query.count()}")
        print(f"Subscriptions: {Subscription.query.count()}")
        print(f"Payments: {Payment.query.count()}")
        print(f"Classes: {ClassSession.query.count()}")
        print(f"Enrollments: {Enrollment.query.count()}")
        print(f"Check-ins: {CheckIn.query.count()}")
        print(f"Workout Plans: {WorkoutPlan.query.count()}")
        print(f"Workout Items: {WorkoutItem.query.count()}")

        print("\n Login Credentials:")
        print("Super Admin:")
        print("admin@fittrack.com")
        print("Admin123!")
        print("\nReceptionist:")
        print("reception@fittrack.com")
        print(" Reception123!")
        print("\nTrainer:")
        print("sara@fittrack.com")
        print("Trainer123!")
        print("\nMember:")
        print("ahmed@example.com")
        print("Member123!")
        print("\nReady to test the API!")


if __name__ == "__main__":
    seed_database()