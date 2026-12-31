import datetime
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

start_date = datetime.date(2027, 1, 1)
end_date = datetime.date(2027, 2, 28)
first_monday = start_date - datetime.timedelta(days=start_date.weekday())

# 24 Equipment Types Inventory (grouped by category)
EQUIPMENT_INVENTORY = [
    # 1. Cardio equipment
    {"id": "treadmill", "name": "Treadmill", "category": "Cardio", "muscles": "Conditioning, Fat Loss, Recovery"},
    {"id": "elliptical", "name": "Elliptical / Cross Trainer", "category": "Cardio", "muscles": "Low-Impact Cardio, Full Body"},
    {"id": "exercise_bike", "name": "Exercise Bike", "category": "Cardio", "muscles": "Quads, Endurance, Active Recovery"},
    # 2. Benches and racks
    {"id": "flat_bench", "name": "Flat Bench", "category": "Benches & Racks", "muscles": "Chest, Triceps, DB Rows"},
    {"id": "adjustable_bench", "name": "Adjustable Bench (Incline/Decline)", "category": "Benches & Racks", "muscles": "Upper Chest, Shoulders, Seated Curls"},
    {"id": "squat_rack", "name": "Squat Rack / Power Rack", "category": "Benches & Racks", "muscles": "Quads, Glutes, Hamstrings, Overhead Press"},
    {"id": "bench_press_station", "name": "Bench Press Station", "category": "Benches & Racks", "muscles": "Barbell Chest Press, Triceps"},
    # 3. Cable machines
    {"id": "dual_pulley", "name": "Dual Pulley / Cable Crossover", "category": "Cable Machines", "muscles": "Chest Flyes, Side Delts, Face Pulls, Core"},
    {"id": "lat_pulldown", "name": "Lat Pulldown Machine", "category": "Cable Machines", "muscles": "Lats, Upper Back, V-Taper"},
    # 4. Weight machines
    {"id": "chest_press_machine", "name": "Chest Press Machine", "category": "Weight Machines", "muscles": "Mid Chest, Front Delts, Triceps"},
    {"id": "leg_press", "name": "Leg Press (Check Functionality)", "category": "Weight Machines", "muscles": "Quads, Glutes (Fallback: Split Squat)", "note": "Check functionality — fallback included on Leg days"},
    {"id": "leg_extension", "name": "Leg Extension Machine", "category": "Weight Machines", "muscles": "Quads Isolation"},
    # 5. Free weights
    {"id": "dumbbells", "name": "Dumbbells", "category": "Free Weights", "muscles": "Full Body Hypertrophy & Unilateral"},
    {"id": "barbell", "name": "Barbell", "muscles": "Compound Strength (Squat, Bench, RDL, Row)", "category": "Free Weights"},
    {"id": "weight_plates", "name": "Weight Plates", "category": "Free Weights", "muscles": "Progressive Overload Loading"},
    {"id": "kettlebell", "name": "Kettlebell", "category": "Free Weights", "muscles": "Posterior Chain, Conditioning, Goblet Squat"},
    {"id": "medicine_ball", "name": "Medicine Ball", "category": "Free Weights", "muscles": "Core Rotation, Slams, Conditioning"},
    # 6. Cable attachments
    {"id": "lat_bar", "name": "Lat Bar Attachment", "category": "Cable Attachments", "muscles": "Wide-Grip Lats & Pulldowns"},
    {"id": "straight_bar", "name": "Straight Bar Attachment", "category": "Cable Attachments", "muscles": "Tricep Pushdowns, Cable Curls"},
    {"id": "rope", "name": "Tricep Rope Attachment", "category": "Cable Attachments", "muscles": "Tricep Extensions, Face Pulls, Cable Crunches"},
    {"id": "d_handle", "name": "D-Handle Attachment", "category": "Cable Attachments", "muscles": "Single-Arm Cable Rows, Lateral Raises, Flyes"},
    {"id": "ez_curl_bar", "name": "EZ Curl Bar", "category": "Cable Attachments", "muscles": "Preacher Curls, Skullcrushers"},
    {"id": "ankle_strap", "name": "Ankle Strap Attachment", "category": "Cable Attachments", "muscles": "Glute Kickbacks, Hip Abduction"},
    # 7. Other equipment
    {"id": "pullup_bar", "name": "Pull-up / Chin-up Bar", "category": "Other Equipment", "muscles": "Lats, Biceps, Core Hanging Leg Raises"},
    {"id": "preacher_curl_bench", "name": "Preacher Curl Bench", "category": "Other Equipment", "muscles": "Biceps Peak & Brachialis Isolation"},
]

# Verified Gym Exercise Library (each mapped to equipment + verified YouTube form video)
EXERCISES = {
    # CHEST & PUSH
    "barbell_bench_press": {
        "name": "Barbell Bench Press",
        "eq": "bench_press_station",
        "eqLabel": "Bench Press Station + Barbell",
        "yt": "https://www.youtube.com/watch?v=rT7DgCr-3pg",
        "ytLabel": "Scott Herman — Barbell Bench Press Form"
    },
    "incline_db_press": {
        "name": "Incline Dumbbell Press",
        "eq": "adjustable_bench",
        "eqLabel": "Adjustable Bench + Dumbbells",
        "yt": "https://www.youtube.com/watch?v=8iPEnn-ltC8",
        "ytLabel": "Scott Herman — Incline DB Press Form"
    },
    "chest_press_machine": {
        "name": "Seated Chest Press Machine",
        "eq": "chest_press_machine",
        "eqLabel": "Chest Press Machine",
        "yt": "https://www.youtube.com/watch?v=xUm0BiZCWlQ",
        "ytLabel": "Scott Herman — Machine Chest Press"
    },
    "cable_crossover": {
        "name": "Dual Pulley Cable Flyes / Crossover",
        "eq": "dual_pulley",
        "eqLabel": "Dual Pulley + D-Handles",
        "yt": "https://www.youtube.com/watch?v=taI4XduLpTk",
        "ytLabel": "LIVESTRONG — Standing Cable Crossover"
    },
    "flat_db_press": {
        "name": "Flat Dumbbell Bench Press",
        "eq": "flat_bench",
        "eqLabel": "Flat Bench + Dumbbells",
        "yt": "https://www.youtube.com/watch?v=VmB1G1K7v94",
        "ytLabel": "Scott Herman — Dumbbell Bench Press"
    },

    # SHOULDERS
    "db_shoulder_press": {
        "name": "Seated DB Overhead Press",
        "eq": "adjustable_bench",
        "eqLabel": "Adjustable Bench + Dumbbells",
        "yt": "https://www.youtube.com/watch?v=qEwKCR5JCog",
        "ytLabel": "Scott Herman — DB Shoulder Press"
    },
    "db_lateral_raise": {
        "name": "Strict DB Lateral Raise",
        "eq": "dumbbells",
        "eqLabel": "Dumbbells",
        "yt": "https://www.youtube.com/watch?v=3VcKaXpzqRo",
        "ytLabel": "Scott Herman — DB Side Lateral Raise"
    },
    "cable_lateral_raise": {
        "name": "Single-Arm Cable Lateral Raise",
        "eq": "dual_pulley",
        "eqLabel": "Dual Pulley + D-Handle",
        "yt": "https://www.youtube.com/watch?v=PPrzBWZDOhA",
        "ytLabel": "Testosterone Nation — Cable Lateral Raise"
    },
    "face_pulls": {
        "name": "Cable Rope Face Pulls",
        "eq": "dual_pulley",
        "eqLabel": "Dual Pulley + Rope",
        "yt": "https://www.youtube.com/watch?v=rep-qVOkqgk",
        "ytLabel": "Scott Herman — Face Pull Form"
    },

    # TRICEPS
    "rope_pushdown": {
        "name": "Cable Rope Tricep Pushdown",
        "eq": "rope",
        "eqLabel": "Dual Pulley + Rope",
        "yt": "https://www.youtube.com/watch?v=vB5OHsJ3EME",
        "ytLabel": "Scott Herman — Rope Tricep Pushdown"
    },
    "straight_bar_pushdown": {
        "name": "Straight Bar Tricep Pushdown",
        "eq": "straight_bar",
        "eqLabel": "Dual Pulley + Straight Bar",
        "yt": "https://www.youtube.com/watch?v=2-LAMcpzODU",
        "ytLabel": "Scott Herman — Straight Bar Pushdown"
    },
    "overhead_rope_ext": {
        "name": "Overhead Cable Rope Extension",
        "eq": "rope",
        "eqLabel": "Dual Pulley + Rope",
        "yt": "https://www.youtube.com/watch?v=U_qMtEvHuQM",
        "ytLabel": "StrengthLog — Cable Rope Overhead Triceps Extension"
    },

    # BACK & PULL
    "lat_pulldown": {
        "name": "Wide-Grip Lat Pulldown",
        "eq": "lat_pulldown",
        "eqLabel": "Lat Pulldown + Lat Bar",
        "yt": "https://www.youtube.com/watch?v=CAwf7n6Luuc",
        "ytLabel": "Scott Herman — Wide-Grip Lat Pulldown"
    },
    "close_grip_pulldown": {
        "name": "Close-Grip / Neutral Lat Pulldown",
        "eq": "lat_pulldown",
        "eqLabel": "Lat Pulldown + D-Handle",
        "yt": "https://www.youtube.com/watch?v=ecRF8ERf2q4",
        "ytLabel": "Bodybuilding.com — Close-Grip Lat Pulldown"
    },
    "pullups": {
        "name": "Bodyweight Pull-Ups / Assisted",
        "eq": "pullup_bar",
        "eqLabel": "Pull-Up Bar",
        "yt": "https://www.youtube.com/watch?v=eGo4IYlbE5g",
        "ytLabel": "Calisthenicmovement — Perfect Pull-Up"
    },
    "seated_cable_row": {
        "name": "Dual Pulley Seated Cable Row",
        "eq": "dual_pulley",
        "eqLabel": "Dual Pulley + D-Handles",
        "yt": "https://www.youtube.com/watch?v=GZbfZ033f74",
        "ytLabel": "Scott Herman — Seated Cable Row"
    },
    "barbell_row": {
        "name": "Bent-Over Barbell Row",
        "eq": "barbell",
        "eqLabel": "Barbell + Weight Plates",
        "yt": "https://www.youtube.com/watch?v=FWJR5Ve8bnQ",
        "ytLabel": "Max Euceda — Barbell Row Form"
    },
    "single_arm_db_row": {
        "name": "Single-Arm Dumbbell Row",
        "eq": "flat_bench",
        "eqLabel": "Flat Bench + Dumbbell",
        "yt": "https://www.youtube.com/watch?v=pYcpY20QaE8",
        "ytLabel": "Scott Herman — Single-Arm DB Row"
    },

    # BICEPS
    "ez_preacher_curl": {
        "name": "EZ-Bar Preacher Curl",
        "eq": "preacher_curl_bench",
        "eqLabel": "Preacher Curl Bench + EZ Bar",
        "yt": "https://www.youtube.com/watch?v=fIWP-FRFNU0",
        "ytLabel": "KAGED — EZ-Bar Preacher Curl"
    },
    "db_bicep_curl": {
        "name": "Incline / Standing DB Bicep Curl",
        "eq": "dumbbells",
        "eqLabel": "Dumbbells + Adjustable Bench",
        "yt": "https://www.youtube.com/watch?v=in7PaeYlhrM",
        "ytLabel": "Mind Pump TV — DB Bicep Curls"
    },
    "db_hammer_curl": {
        "name": "Neutral Grip DB Hammer Curl",
        "eq": "dumbbells",
        "eqLabel": "Dumbbells",
        "yt": "https://www.youtube.com/watch?v=zC3nLlEvin4",
        "ytLabel": "Scott Herman — Hammer Curl Form"
    },
    "cable_bicep_curl": {
        "name": "Straight Bar Cable Bicep Curl",
        "eq": "straight_bar",
        "eqLabel": "Dual Pulley + Straight Bar",
        "yt": "https://www.youtube.com/watch?v=NFzTWp2qpiE",
        "ytLabel": "Fit Father Project — Cable Bicep Curl"
    },

    # LEGS
    "barbell_squat": {
        "name": "Barbell Back Squat",
        "eq": "squat_rack",
        "eqLabel": "Squat Rack + Barbell",
        "yt": "https://www.youtube.com/watch?v=ultWZbUMPL8",
        "ytLabel": "CrossFit — How To Squat"
    },
    "leg_press": {
        "name": "Leg Press Machine (Alt: DB Bulgarian Split Squat)",
        "eq": "leg_press",
        "eqLabel": "Leg Press (Check Functionality)",
        "yt": "https://www.youtube.com/watch?v=IZxyjW7MPJQ",
        "ytLabel": "Scott Herman — Leg Press Form",
        "fallback": "If Leg Press is out of service, do 3–4 sets × 10/leg DB Bulgarian Split Squats on Flat Bench."
    },
    "leg_extension": {
        "name": "Leg Extension Machine",
        "eq": "leg_extension",
        "eqLabel": "Leg Extension Machine",
        "yt": "https://www.youtube.com/watch?v=YyvSfVjQeL0",
        "ytLabel": "Scott Herman — Leg Extension Form"
    },
    "barbell_rdl": {
        "name": "Barbell Romanian Deadlift (RDL)",
        "eq": "barbell",
        "eqLabel": "Squat Rack + Barbell",
        "yt": "https://www.youtube.com/watch?v=_oyxCn2iSjU",
        "ytLabel": "Jeff Nippard — Romanian Deadlift Guide"
    },
    "kb_goblet_squat": {
        "name": "Kettlebell Goblet Squat",
        "eq": "kettlebell",
        "eqLabel": "Kettlebell",
        "yt": "https://www.youtube.com/watch?v=LVqpiSrnNbA",
        "ytLabel": "OriGym — Kettlebell Goblet Squat"
    },
    "kb_swing": {
        "name": "Kettlebell Swings (Posterior & Conditioning)",
        "eq": "kettlebell",
        "eqLabel": "Kettlebell",
        "yt": "https://www.youtube.com/watch?v=YSxHifyI6s8",
        "ytLabel": "Men’s Health — Kettlebell Swing Form"
    },
    "walking_lunges": {
        "name": "Dumbbell Walking Lunges",
        "eq": "dumbbells",
        "eqLabel": "Dumbbells",
        "yt": "https://www.youtube.com/watch?v=I_rMQRrwseI",
        "ytLabel": "Live Lean TV Daily Exercises — Dumbbell Walking Lunge"
    },
    "calf_raise": {
        "name": "Standing Barbell / DB Calf Raise",
        "eq": "weight_plates",
        "eqLabel": "Weight Plates + Dumbbells",
        "yt": "https://www.youtube.com/watch?v=wxwY7GXxL4k",
        "ytLabel": "Bodybuilding.com — Standing Dumbbell Calf Raises"
    },

    # CORE, CONDITIONING & MOBILITY
    "cable_crunch": {
        "name": "Kneeling Rope Cable Crunch",
        "eq": "rope",
        "eqLabel": "Dual Pulley + Rope",
        "yt": "https://www.youtube.com/watch?v=2fbujeH3F0E",
        "ytLabel": "Scott Herman — Cable Rope Crunch"
    },
    "hanging_leg_raise": {
        "name": "Hanging Knee / Leg Raises",
        "eq": "pullup_bar",
        "eqLabel": "Pull-Up Bar",
        "yt": "https://www.youtube.com/watch?v=hdng3Nm1x_E",
        "ytLabel": "Scott Herman — Hanging Leg Raise"
    },
    "med_ball_twist": {
        "name": "Medicine Ball Russian Twists",
        "eq": "medicine_ball",
        "eqLabel": "Medicine Ball",
        "yt": "https://www.youtube.com/watch?v=rqjslVSWLYI",
        "ytLabel": "OriGym — Medicine Ball Russian Twist"
    },
    "treadmill_incline": {
        "name": "Treadmill Incline Walk (10–12% Incline)",
        "eq": "treadmill",
        "eqLabel": "Treadmill",
        "yt": None,
        "ytLabel": None
    },
    "elliptical_hiit": {
        "name": "Elliptical / Cross Trainer Conditioning",
        "eq": "elliptical",
        "eqLabel": "Elliptical / Cross Trainer",
        "yt": None,
        "ytLabel": None
    },
    "exercise_bike": {
        "name": "Exercise Bike Steady-State / Intervals",
        "eq": "exercise_bike",
        "eqLabel": "Exercise Bike",
        "yt": None,
        "ytLabel": None
    },
    "worlds_greatest_stretch": {
        "name": "World's Greatest Stretch & Hip Opener",
        "eq": "flat_bench",
        "eqLabel": "Mobility (Bodyweight)",
        "yt": "https://www.youtube.com/watch?v=-CiWQ2IvY34",
        "ytLabel": "Squat University — World's Greatest Stretch"
    },
    "t_spine_opener": {
        "name": "Thoracic Spine & Shoulder Mobility",
        "eq": "flat_bench",
        "eqLabel": "Mobility (Bodyweight)",
        "yt": "https://www.youtube.com/watch?v=9LJDGUulS_8",
        "ytLabel": "Squat University — Thoracic Spine Mobility"
    }
}

def make_ex(day_num, idx, key, sets, reps, load, tempo, rest):
    info = EXERCISES[key]
    obj = {
        "id": f"m_{day_num}_{idx}",
        "name": info["name"],
        "eq": info["eq"],
        "eqLabel": info["eqLabel"],
        "sets": sets,
        "reps": reps,
        "load": load,
        "tempo": tempo,
        "rest": rest,
        "yt": info["yt"],
        "ytLabel": info["ytLabel"]
    }
    if "fallback" in info:
        obj["fallback"] = info["fallback"]
    return obj

def build_template(template_type, day_num, sets_count, rest_time):
    if template_type == "Push":
        return {
            "bodyPart": "Push",
            "title": "Push Strength — Chest, Delts & Triceps",
            "exercises": [
                make_ex(day_num, 1, "barbell_bench_press", sets_count, "6–10 reps", "Progressive Barbell", "2-1-1-0", "90–120s"),
                make_ex(day_num, 2, "incline_db_press", sets_count, "10–12 reps", "Moderate-Heavy DBs", "3-1-1-0", rest_time),
                make_ex(day_num, 3, "chest_press_machine", sets_count, "10–12 reps", "Controlled Stack", "2-1-1-0", rest_time),
                make_ex(day_num, 4, "db_lateral_raise", sets_count + 1, "12–15 reps", "Light-Mod DBs", "3-1-1-0", "60s"),
                make_ex(day_num, 5, "cable_crossover", 3, "12–15 reps", "Dual Pulley", "2-1-1-0", "60s"),
                make_ex(day_num, 6, "rope_pushdown", sets_count, "12–15 reps", "Cable Rope", "2-1-1-0", "60s"),
                make_ex(day_num, 7, "treadmill_incline", 1, "15 mins", "10% Incline · 5.0 km/h", "Steady Zone 2", "—")
            ]
        }
    elif template_type == "Pull":
        return {
            "bodyPart": "Pull",
            "title": "Pull Hypertrophy — V-Taper Lats, Rear Delts & Biceps",
            "exercises": [
                make_ex(day_num, 1, "lat_pulldown", sets_count, "10–12 reps", "Lat Bar", "2-1-1-0", rest_time),
                make_ex(day_num, 2, "seated_cable_row", sets_count, "10–12 reps", "Dual Pulley", "2-1-1-0", rest_time),
                make_ex(day_num, 3, "single_arm_db_row", 3, "10–12 / side", "Heavy DB", "2-1-1-0", rest_time),
                make_ex(day_num, 4, "face_pulls", sets_count, "15 reps", "Cable Rope", "2-2-1-0", "60s"),
                make_ex(day_num, 5, "ez_preacher_curl", sets_count, "10–12 reps", "EZ Curl Bar", "3-1-1-0", "60s"),
                make_ex(day_num, 6, "db_hammer_curl", 3, "12 reps", "Dumbbells", "2-1-1-0", "60s"),
                make_ex(day_num, 7, "elliptical_hiit", 1, "15 mins", "Moderate Resistance", "Steady Pace", "—")
            ]
        }
    elif template_type == "Legs":
        return {
            "bodyPart": "Legs",
            "title": "Legs & Cable Core — Quads, Hamstrings & Calves",
            "exercises": [
                make_ex(day_num, 1, "barbell_squat", sets_count, "8–10 reps", "Squat Rack Barbell", "3-1-1-0", "120s"),
                make_ex(day_num, 2, "leg_press", sets_count, "10–12 reps", "Leg Press Stack", "3-1-1-0", "90s"),
                make_ex(day_num, 3, "leg_extension", sets_count, "12–15 reps", "Leg Ext Stack", "2-1-1-0", "60s"),
                make_ex(day_num, 4, "barbell_rdl", sets_count, "10–12 reps", "Barbell", "3-1-1-0", "90s"),
                make_ex(day_num, 5, "calf_raise", 4, "15–20 reps", "Plates / DBs", "2-2-1-0", "45s"),
                make_ex(day_num, 6, "cable_crunch", 4, "15 reps", "Dual Pulley Rope", "2-1-1-0", "45s")
            ]
        }
    elif template_type == "Upper":
        return {
            "bodyPart": "Upper",
            "title": "Upper Aesthetic — Upper Chest, Shoulders, Lats & Arms",
            "exercises": [
                make_ex(day_num, 1, "incline_db_press", sets_count, "8–12 reps", "Adjustable Bench", "3-1-1-0", rest_time),
                make_ex(day_num, 2, "close_grip_pulldown", sets_count, "10–12 reps", "Lat Pulldown", "2-1-1-0", rest_time),
                make_ex(day_num, 3, "db_shoulder_press", sets_count, "10–12 reps", "Seated DBs", "2-1-1-0", rest_time),
                make_ex(day_num, 4, "cable_lateral_raise", sets_count, "12–15 / side", "Dual Pulley", "2-1-1-0", "45s"),
                make_ex(day_num, 5, "straight_bar_pushdown", 3, "12–15 reps", "Cable Straight Bar", "2-1-1-0", "45s"),
                make_ex(day_num, 6, "cable_bicep_curl", 3, "12–15 reps", "Cable Straight Bar", "2-1-1-0", "45s"),
                make_ex(day_num, 7, "treadmill_incline", 1, "15 mins", "10% Incline Walk", "Steady", "—")
            ]
        }
    elif template_type == "Lower":
        return {
            "bodyPart": "Lower",
            "title": "Lower Athletic & Conditioning — Posterior Chain & Core",
            "exercises": [
                make_ex(day_num, 1, "barbell_rdl", sets_count, "8–10 reps", "Squat Rack Barbell", "3-1-1-0", "90s"),
                make_ex(day_num, 2, "kb_goblet_squat", sets_count, "12–15 reps", "Heavy Kettlebell", "3-1-1-0", rest_time),
                make_ex(day_num, 3, "walking_lunges", 3, "12 / leg", "Dumbbells", "Controlled", rest_time),
                make_ex(day_num, 4, "leg_extension", 3, "15 reps", "Leg Ext Machine", "2-1-1-0", "60s"),
                make_ex(day_num, 5, "kb_swing", 4, "15 reps", "Kettlebell", "Explosive Hip Hinge", "60s"),
                make_ex(day_num, 6, "hanging_leg_raise", 3, "12–15 reps", "Pull-Up Bar", "Controlled", "45s"),
                make_ex(day_num, 7, "exercise_bike", 1, "15 mins", "Intervals (30s fast/60s easy)", "Conditioning", "—")
            ]
        }
    elif template_type == "CoreCardio":
        return {
            "bodyPart": "Core & Cardio",
            "title": "Core Sculpt, Weak-Point Pump & Cardio Conditioning",
            "exercises": [
                make_ex(day_num, 1, "cable_crunch", 4, "15–20 reps", "Dual Pulley Rope", "2-1-1-0", "45s"),
                make_ex(day_num, 2, "med_ball_twist", 4, "20 twists", "Medicine Ball", "Controlled", "45s"),
                make_ex(day_num, 3, "hanging_leg_raise", 3, "12–15 reps", "Pull-Up Bar", "Slow Eccentric", "45s"),
                make_ex(day_num, 4, "face_pulls", 3, "15–20 reps", "Cable Rope", "2-2-1-0", "45s"),
                make_ex(day_num, 5, "calf_raise", 4, "15–20 reps", "Weight Plates", "2-2-1-0", "45s"),
                make_ex(day_num, 6, "treadmill_incline", 1, "25 mins", "10–12% Incline · 5.2 km/h", "Fat Burn Zone 2", "—")
            ]
        }
    else:  # Rest
        return {
            "bodyPart": "Rest",
            "title": "Full Rest, Mobility & Recovery (Optional Light Cardio)",
            "exercises": [
                make_ex(day_num, 1, "worlds_greatest_stretch", 2, "5 / side", "Bodyweight", "Deep Breathing", "30s"),
                make_ex(day_num, 2, "t_spine_opener", 2, "10 / side", "Bodyweight", "Slow Rotation", "30s"),
                make_ex(day_num, 3, "exercise_bike", 1, "15–20 mins (Optional)", "Light Recovery Spin", "Easy Zone 1", "—")
            ]
        }

def make_warmup(template_type, day_num):
    if template_type in ("Push", "Pull", "Upper"):
        focus, coach, video = "Upper body", "MadFit", "mf6CZ5_7dfc"
    elif template_type in ("Legs", "Lower"):
        focus, coach, video = "Lower body", "Chloe Ting", "V5zxRj3MPXA"
    else:
        focus, coach, video = "Full body", "Caroline Girvan", "c0VxUFHdYzs"
    return {
        "id": f"warmup_{day_num}",
        "kind": "warmup",
        "name": f"{focus} warm-up",
        "eqLabel": "No equipment",
        "duration": "5 min",
        "coach": coach,
        "yt": f"https://www.youtube.com/watch?v={video}",
        "ytLabel": "Follow along on YouTube"
    }


days_data = []
curr = start_date
day_num = 1

while curr <= end_date:
    date_str = curr.strftime("%Y-%m-%d")
    weekday_str = curr.strftime("%A")
    weekday_idx = curr.weekday()  # Mon=0, Tue=1, Wed=2, Thu=3, Fri=4, Sat=5, Sun=6
    week_num = (curr - first_monday).days // 7 + 1
    is_hometown_week = (week_num % 3 == 0)

    # 3-Phase Periodization (59 days)
    if week_num <= 3:
        phase = 1
        phase_name = "Phase 1 — Neural Adaptation & Compound Form"
        tempo_note = "3 sets · 2 RIR · Master Barbell Squat, Bench, Lat Pulldown & RDL form."
        rest_time = "75–90s"
        sets_count = 3
    elif week_num <= 6:
        phase = 2
        phase_name = "Phase 2 — Hypertrophy & Progressive Overload"
        tempo_note = "4 sets · 1–2 RIR · Add load or reps every week on compounds & cables."
        rest_time = "60–75s"
        sets_count = 4
    else:
        phase = 3
        phase_name = "Phase 3 — Aesthetic V-Taper & Conditioning"
        tempo_note = "4 sets · 0–1 RIR · Lateral delts, upper chest, lat width + incline cardio."
        rest_time = "45–60s"
        sets_count = 4

    # Weekly Split:
    # Normal weeks (week_num % 3 != 0): Mon=Push, Tue=Pull, Wed=Rest (swappable!), Thu=Legs, Fri=Upper, Sat=Lower, Sun=CoreCardio
    # Home Town weeks (week_num % 3 == 0): Mon=Push, Tue=Pull, Wed=Legs, Thu=Upper, Fri=Lower, Sat=CoreCardio, Sun=Rest
    if is_hometown_week:
        split_map = {
            0: "Push",
            1: "Pull",
            2: "Legs",
            3: "Upper",
            4: "Lower",
            5: "CoreCardio",
            6: "Rest",
        }
    else:
        split_map = {
            0: "Push",
            1: "Pull",
            2: "Rest",
            3: "Legs",
            4: "Upper",
            5: "Lower",
            6: "CoreCardio",
        }

    template_type = split_map[weekday_idx]
    built = build_template(template_type, day_num, sets_count, rest_time)

    if template_type != "Rest":
        built["exercises"].insert(0, make_warmup(template_type, day_num))

    # Consistent PG / Room Daily Nutrition & Supplements (No PG Chicken Feast)
    nutrition = {
        "highlight": "🥚 4 Eggs (2 AM / 2 PM) · 🍌 2 Bananas · 🌱 Sprouts + 5 Almonds · 🥤 1 Scoop Whey · 💊 Omega-3",
        "breakfast": "2 Whole Boiled Eggs + PG Breakfast + 1 Banana + 1 Omega-3 Fish Oil Tablet",
        "lunch": "PG Mess Lunch (Rotis / Rice, 2 bowls Dal, Sabzi, Curd/Dahi)",
        "snack": "Moong Sprouts + 5 Almonds + 1 Banana + 1 tbsp High-Protein Peanut Butter + 1 Scoop Protein Powder",
        "dinner": "2 Whole Boiled Eggs + PG Mess Dinner (3 Rotis, Dal, Sabzi)",
        "estProtein": "~115–125g"
    }

    day_obj = {
        "day": day_num,
        "date": date_str,
        "weekday": weekday_str,
        "week": week_num,
        "isHometownWeek": is_hometown_week,
        "phase": phase,
        "phaseName": phase_name,
        "bodyPart": built["bodyPart"],
        "title": built["title"],
        "tempoNote": tempo_note,
        "morning": built["exercises"],
        "nutrition": nutrition
    }

    days_data.append(day_obj)
    curr += datetime.timedelta(days=1)
    day_num += 1

print(f"Generated {len(days_data)} days successfully!")

# Write to workout_data.js
js_content = f"// 59-Day Gym & PG Nutrition Transformation Dataset (Jan 1, 2027 to Feb 28, 2027)\nconst WORKOUT_PLAN = {json.dumps(days_data, indent=2)};\nconst EQUIPMENT_INVENTORY = {json.dumps(EQUIPMENT_INVENTORY, indent=2)};\n"
with open(BASE_DIR / "workout_data.js", "w") as f:
    f.write(js_content)

# Write to workout_plan.json
with open(BASE_DIR / "workout_plan.json", "w") as f:
    json.dump(days_data, f, indent=2)

print("Saved workout_data.js and workout_plan.json!")
