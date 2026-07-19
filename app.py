import streamlit as st
import math
import pandas as pd
from datetime import datetime
import json

# --- I18N ---
LANGUAGES = {
    "en": {
        # General UI
        "title": "Intelligent Powerlifting Training Assistant 🏋️",
        "language_selector_label": "Language",
        "reset_button": "Reset and Start Over",
        "current_maxes_header": "Current 1-Rep Max (1RM)",
        "squat": "Squat",
        "bench_press": "Bench Press",
        "deadlift": "Deadlift",
        # Tabs
        "tab_plan": "Training Plan",
        "tab_stats": "Progress & Stats",
        "tab_history": "Plan History",
        # Welcome Screen
        "welcome_header": "Step 1: Enter Your Current 1-Rep Max (1RM)",
        "welcome_subheader": "Enter your maxes in kg. Your first 4-week training cycle will be generated based on them.",
        "start_cycle_button": "Start Training Cycle",
        # Training Plan Tab
        "cycle_header": "Cycle {cycle_num} / {week_title}",
        "week_title_format": "Week {week_num}: {reps_scheme}",
        "deload_week_title": "Week {week_num}: Deload",
        "ai_feedback_header": "💡 AI Coach Tips After Last Week",
        "export_header": "📥 Export Plan",
        "download_button": "Download Plan (for Print / PDF)",
        "feedback_form_header": "✍️ Weekly Feedback - Log AMRAP Results",
        "feedback_form_subheader": "Enter how many reps you completed in the last, heaviest set (AMRAP) and rate its difficulty (RPE).",
        "reps_with_weight_label": "Reps with {weight} kg",
        "rpe_label": "RPE (Difficulty)",
        "submit_feedback_button": "✅ Save Results & Proceed to Next Week",
        "end_deload_button": "Finish Deload and See Cycle Summary",
        "mark_as_done_button": "✅ Mark as Completed",
        "toast_workout_saved": "Workout '{workout_name}' saved to history!",
        # Cycle End Screen
        "cycle_end_header": "🎉 Cycle {cycle_num} Complete! Time for a Summary.",
        "cycle_end_subheader": "We are analyzing your results from the last 3 weeks to plan the next step.",
        "cycle_success_header": "**Congratulations! Cycle completed successfully!**",
        "cycle_success_subheader": "You've met all targets. Time to increase the load.",
        "suggested_progression_header": "Suggested progression for the next cycle:",
        "new_squat_max": "New Squat Max",
        "new_bench_max": "New Bench Press Max",
        "new_deadlift_max": "New Deadlift Max",
        "start_new_cycle_button": "Start New Cycle with Suggested Maxes!",
        "cycle_fail_header": "**Cycle was not fully completed.**",
        "cycle_fail_subheader": "In one of the weeks, the minimum number of reps was not achieved. This is normal and part of the process.",
        "cycle_fail_suggestion": "We suggest repeating the cycle with the same weights to build a more solid base and prepare for future progression.",
        "repeat_cycle_button": "Repeat Cycle with the Same Maxes",
        # Stats Tab
        "stats_header": "📈 Progress & Stats",
        "log_single_workout_header": "Log a Single Workout",
        "log_workout_button": "Log Workout",
        "single_workout_logged_toast": "Logged: {lift} {weight}kg x {reps} reps!",
        "body_measurements_header": "Body Measurements",
        "current_weight_label": "Your current weight (kg)",
        "other_measurements_label": "Other measurements (e.g., arm circumference in cm)",
        "save_measurement_button": "Save Measurement",
        "measurement_saved_toast": "Measurement saved!",
        "measurements_history_header": "Measurement History:",
        "weight_chart_header": "Weight Chart:",
        "training_stats_header": "Training Statistics",
        "no_history_info": "No training history. Complete a week to see stats here.",
        "e1rm_chart_header": "Estimated 1RM (e1RM) Chart Over Time:",
        "amrap_history_header": "Full AMRAP Set History:",
        "completed_workouts_log_header": "Completed Workouts Log",
        "no_completed_workouts_info": "No saved workouts. Complete a workout on the 'Training Plan' tab to see it here.",
        # Plan History Tab
        "plan_history_header": "📖 Training Plan History",
        "no_plan_history_info": "No saved plans. Your plans will appear here as you progress through the weeks.",
        "plan_history_expander_title": "Cycle {cykl}, Week {tydzien_hist} (generated {data_hist})",
        # Dataframe columns
        "df_col_date": "Date",
        "df_col_weight": "Weight (kg)",
        "df_col_other": "Other",
        "df_col_cycle": "Cycle",
        "df_col_week": "Week",
        "df_col_lift": "Lift",
        "df_col_load": "Load",
        "df_col_reps": "Reps",
        "df_col_e1rm": "e1RM",
        "df_col_workout_day": "Workout Day",
        "df_col_type": "Type",
        "amrap": "AMRAP",
        "custom": "Custom",
        # Exercise & Day Names
        "day_1_title": "Day 1: Squat & Lower Body",
        "day_2_title": "Day 2: Bench Press & Upper Body",
        "day_3_title": "Day 3: Deadlift & Posterior Chain",
        "exercise_squat": "Squat",
        "exercise_squat_paused": "Squat with 2s pause",
        "exercise_bench_light": "Bench Press (light)",
        "exercise_pullups": "Pull-ups (overhand grip)",
        "exercise_lunges": "Dumbbell Lunges",
        "exercise_plank": "Plank",
        "exercise_bench": "Bench Press",
        "exercise_bench_paused": "Bench Press with 1s pause on chest",
        "exercise_barbell_row": "Barbell Bent-Over Row",
        "exercise_dips": "Dips",
        "exercise_face_pulls": "Face Pulls",
        "exercise_lat_raises": "Dumbbell Lateral Raises",
        "exercise_deadlift": "Deadlift",
        "exercise_deadlift_paused": "Deadlift with pause below the knee",
        "exercise_rdl": "Romanian Deadlift (RDL) with Dumbbells",
        "exercise_hyperextensions": "Back Extensions on Roman Bench",
        "exercise_arm_superseries": "Arms Superset (finisher)",
        "arm_ss_1a": "1a: Standing EZ-Bar Curl",
        "arm_ss_1b": "1b: Seated Two-Hand Dumbbell French Press",
        # AI Feedback
        "feedback_heavy_day": "Tough day, it happens to everyone. The important thing is you got the workout done. Focus on recovery, and you'll be better next time!",
        "feedback_missed_goal": "You missed the target slightly, but don't worry. An off day is normal. Listen to your body.",
        "feedback_huge_success_low_rpe": "Incredible work! {reps} reps at RPE {rpe} is a phenomenal result. You're on fire! Expect a big strength jump.",
        "feedback_huge_success_high_rpe": "You crushed that goal! {reps} reps is a great result. It's clear you're working hard. Keep it up!",
        "feedback_solid_progress_low_rpe": "Great progress! {reps} reps at RPE {rpe} shows you still have plenty in the tank. You're on the right track.",
        "feedback_solid_progress_high_rpe": "Good, solid work! {reps} reps is exactly what we're looking for. The progress is steady.",
        "feedback_on_track_low_rpe": "Target achieved with reps in reserve. Very good. Technique and control are key, and you've got it.",
        "feedback_on_track_high_rpe": "Target achieved, you fought till the end. These are the sets that build character and strength. Awesome!",
    },
    "pl": {
        # General UI
        "title": "Inteligentny Asystent Treningu Trójbojowego 🏋️",
        "language_selector_label": "Język",
        "reset_button": "Zresetuj i zacznij od nowa",
        "current_maxes_header": "Aktualne Maksy (1RM)",
        "squat": "Przysiad",
        "bench_press": "Wyciskanie leżąc",
        "deadlift": "Martwy ciąg",
        # Tabs
        "tab_plan": "Plan Treningowy",
        "tab_stats": "Progres i Statystyki",
        "tab_history": "Historia Planów",
        # Welcome Screen
        "welcome_header": "Krok 1: Wprowadź swoje aktualne wyniki maksymalne (1RM)",
        "welcome_subheader": "Wprowadź swoje maksy w kg. Na ich podstawie zostanie wygenerowany Twój pierwszy 4-tygodniowy cykl treningowy.",
        "start_cycle_button": "Rozpocznij cykl treningowy",
        # Training Plan Tab
        "cycle_header": "Cykl {cycle_num} / {week_title}",
        "week_title_format": "Tydzień {week_num}: {reps_scheme}",
        "deload_week_title": "Tydzień {week_num}: Deload",
        "ai_feedback_header": "💡 Wskazówki od Trenera AI po ostatnim tygodniu",
        "export_header": "📥 Eksportuj plan",
        "download_button": "Pobierz plan (do druku / PDF)",
        "feedback_form_header": "✍️ Feedback po tygodniu - Zapisz wyniki AMRAP",
        "feedback_form_subheader": "Wpisz, ile powtórzeń udało Ci się zrobić w ostatniej, najcięższej serii (AMRAP) i oceń jej trudność w skali RPE.",
        "reps_with_weight_label": "Powtórzenia z {weight} kg",
        "rpe_label": "RPE (trudność)",
        "submit_feedback_button": "✅ Zapisz wyniki i przejdź do następnego tygodnia",
        "end_deload_button": "Zakończ Deload i zobacz podsumowanie cyklu",
        "mark_as_done_button": "✅ Oznacz jako ukończony",
        "toast_workout_saved": "Trening '{workout_name}' zapisany w historii!",
        # Cycle End Screen
        "cycle_end_header": "🎉 Cykl {cycle_num} Zakończony! Czas na podsumowanie.",
        "cycle_end_subheader": "Analizujemy Twoje wyniki z ostatnich 3 tygodni, aby zaplanować kolejny krok.",
        "cycle_success_header": "**Gratulacje! Cykl zakończony sukcesem!**",
        "cycle_success_subheader": "Zrealizowałeś wszystkie cele. Czas na zwiększenie obciążenia.",
        "suggested_progression_header": "Sugerowana progresja na kolejny cykl:",
        "new_squat_max": "Nowy maks Przysiad",
        "new_bench_max": "Nowy maks Wyciskanie",
        "new_deadlift_max": "Nowy maks Martwy Ciąg",
        "start_new_cycle_button": "Rozpocznij nowy cykl z sugerowanymi maksami!",
        "cycle_fail_header": "**Cykl nie został w pełni zrealizowany.**",
        "cycle_fail_subheader": "W jednym z tygodni nie udało się osiągnąć minimalnej liczby powtórzeń. To normalne i jest częścią procesu.",
        "cycle_fail_suggestion": "Sugerujemy powtórzenie cyklu z tymi samymi ciężarami, aby zbudować solidniejszą bazę i przygotować się na progresję w przyszłości.",
        "repeat_cycle_button": "Powtórz cykl z tymi samymi maksami",
        # Stats Tab
        "stats_header": "📈 Progres i Statystyki",
        "log_single_workout_header": "Zapisz pojedynczy trening",
        "log_workout_button": "Zapisz trening",
        "single_workout_logged_toast": "Zapisano: {lift} {weight}kg x {reps} powt.!",
        "body_measurements_header": "Pomiary Ciała",
        "current_weight_label": "Twoja aktualna waga (kg)",
        "other_measurements_label": "Inne pomiary (np. obwód ramienia w cm)",
        "save_measurement_button": "Zapisz pomiar",
        "measurement_saved_toast": "Pomiar zapisany!",
        "measurements_history_header": "Historia pomiarów:",
        "weight_chart_header": "Wykres wagi:",
        "training_stats_header": "Statystyki Treningowe",
        "no_history_info": "Brak historii treningów. Ukończ tydzień, aby zobaczyć tutaj statystyki.",
        "e1rm_chart_header": "Wykres szacowanego 1RM (e1RM) w czasie:",
        "amrap_history_header": "Pełna historia serii AMRAP:",
        "completed_workouts_log_header": "Dziennik Ukończonych Treningów",
        "no_completed_workouts_info": "Brak zapisanych treningów. Ukończ trening w zakładce 'Plan Treningowy', aby zobaczyć go tutaj.",
        # Plan History Tab
        "plan_history_header": "📖 Historia Planów Treningowych",
        "no_plan_history_info": "Brak zapisanych planów. Twoje plany pojawią się tutaj, gdy będziesz przechodzić przez kolejne tygodnie.",
        "plan_history_expander_title": "Cykl {cykl}, Tydzień {tydzien_hist} (wygenerowano {data_hist})",
        # Dataframe columns
        "df_col_date": "Data",
        "df_col_weight": "Waga (kg)",
        "df_col_other": "Inne",
        "df_col_cycle": "Cykl",
        "df_col_week": "Tydzień",
        "df_col_lift": "Bój",
        "df_col_load": "Ciężar",
        "df_col_reps": "Powt.",
        "df_col_e1rm": "e1RM",
        "df_col_workout_day": "Dzień treningowy",
        "df_col_type": "Typ",
        "amrap": "AMRAP",
        "custom": "Własny",
        # Exercise & Day Names
        "day_1_title": "Dzień 1: Przysiad i Dolne Partie",
        "day_2_title": "Dzień 2: Wyciskanie i Górne Partie",
        "day_3_title": "Dzień 3: Martwy Ciąg i Tył Taśmy",
        "exercise_squat": "Przysiad",
        "exercise_squat_paused": "Przysiad z pauzą 2s",
        "exercise_bench_light": "Wyciskanie na ławce (lekko)",
        "exercise_pullups": "Podciąganie na drążku (nachwyt)",
        "exercise_lunges": "Zakroki z hantlami",
        "exercise_plank": "Plank (Deska)",
        "exercise_bench": "Wyciskanie na ławce",
        "exercise_bench_paused": "Wyciskanie na ławce z pauzą 1s na klatce",
        "exercise_barbell_row": "Wiosłowanie sztangą w opadzie tułowia",
        "exercise_dips": "Dipy (pompki na poręczach)",
        "exercise_face_pulls": "Przyciąganie liny wyciągu do twarzy (Face Pulls)",
        "exercise_lat_raises": "Wznosy hantli bokiem",
        "exercise_deadlift": "Martwy ciąg",
        "exercise_deadlift_paused": "Martwy ciąg z pauzą pod kolanem",
        "exercise_rdl": "Martwy ciąg rumuński (RDL) z hantlami",
        "exercise_hyperextensions": "Prostowanie grzbietu na ławce rzymskiej",
        "exercise_arm_superseries": "Superseria na ramiona (finisher)",
        "arm_ss_1a": "1a: Uginanie ramion z gryfem łamanym stojąc",
        "arm_ss_1b": "1b: Wyciskanie francuskie hantla oburącz za głowę",
        # AI Feedback
        "feedback_heavy_day": "Ciężki dzień, zdarza się każdemu. Ważne, że trening został zrobiony. Skup się na regeneracji, a następnym razem będzie lepiej!",
        "feedback_missed_goal": "Trochę zabrakło do celu, ale nie przejmuj się. Czasem gorszy dzień to norma. Słuchaj swojego ciała.",
        "feedback_huge_success_low_rpe": "Niesamowita robota! {reps} powtórzeń przy RPE {rpe} to fenomenalny wynik. Jesteś w ogniu! Spodziewaj się dużego skoku siły.",
        "feedback_huge_success_high_rpe": "Zmiażdżyłeś ten cel! {reps} powtórzeń to świetny wynik. Widać, że ciężko pracujesz. Tak trzymać!",
        "feedback_solid_progress_low_rpe": "Świetny progres! {reps} powtórzeń przy RPE {rpe} pokazuje, że masz jeszcze spory zapas mocy. Idziesz w dobrym kierunku.",
        "feedback_solid_progress_high_rpe": "Dobra, solidna robota! {reps} powtórzeń to dokładnie to, o co chodzi. Progres jest stabilny.",
        "feedback_on_track_low_rpe": "Cel osiągnięty z zapasem. Bardzo dobrze. Technika i kontrola są kluczowe, a Ty to masz.",
        "feedback_on_track_high_rpe": "Cel osiągnięty, walka była do końca. To właśnie te serie budują charakter i siłę. Super!",
    }
}

# --- LOGIKA Z PLAN_GENERATOR.PY ---
CYKL_PROCENTY = { # Definicje procentowe i powtórzeń dla każdego tygodnia cyklu
    1: {"procenty": [0.65, 0.75, 0.85], "powtorzenia": ["5", "5", "5+ (AMRAP)"]},
    2: {"procenty": [0.70, 0.80, 0.90], "powtorzenia": ["3", "3", "3+ (AMRAP)"]},
    3: {"procenty": [0.75, 0.85, 0.95], "powtorzenia": ["5", "3", "1+ (AMRAP)"]},
    4: {"procenty": [0.40, 0.50, 0.60], "powtorzenia": ["5", "5", "5"]},  # Deload
}

def oblicz_ciezar_treningowy(maks_1rm: float) -> float:
    """Oblicza 90% ciężaru maksymalnego jako bazę do planu."""
    return maks_1rm * 0.9

def zaokraglij_ciezar(ciezar: float) -> float:
    """Zaokrągla ciężar do najbliższych 2.5 kg, aby pasował do talerzy."""
    return round(ciezar / 2.5) * 2.5

def generuj_plan_dla_tygodnia(siad_max: float, lawa_max: float, ciag_max: float, tydzien: int, t):
    """
    Generuje plan treningowy dla konkretnego tygodnia cyklu 5/3/1.
    """
    if tydzien not in CYKL_PROCENTY: # Zabezpieczenie przed błędnym numerem tygodnia
        return {"Błąd": "Nieprawidłowy numer tygodnia."}

    tm_siad = oblicz_ciezar_treningowy(siad_max)
    tm_lawa = oblicz_ciezar_treningowy(lawa_max)
    tm_ciag = oblicz_ciezar_treningowy(ciag_max)

    schemat = CYKL_PROCENTY[tydzien]
    procenty = schemat["procenty"]
    powtorzenia = schemat["powtorzenia"]

    # Dodanie bardziej zaawansowanych technik w zależności od tygodnia
    cwiczenie_przysiad = t("exercise_squat_paused") if tydzien == 2 else t("exercise_squat")
    cwiczenie_lawa = t("exercise_bench_paused") if tydzien == 2 else t("exercise_bench")
    cwiczenie_ciag = t("exercise_deadlift_paused") if tydzien == 3 else t("exercise_deadlift")

    plan = {
        t("day_1_title"): {
            cwiczenie_przysiad: [
                f"{zaokraglij_ciezar(tm_siad * p)} kg x {r} powt."
                for p, r in zip(procenty, powtorzenia)
            ],
            # Ćwiczenia akcesoryjne
            t("exercise_bench_light"): [
                f"{zaokraglij_ciezar(tm_lawa * 0.6)} kg x 8 powtórzeń (3 serie)"
            ],
            t("exercise_pullups"): ["4 serie x max powtórzeń"],
            t("exercise_lunges"): ["3 serie po 8-10 powtórzeń na nogę"],
            t("exercise_plank"): ["3 serie x max czas"]
        },
        t("day_2_title"): {
            cwiczenie_lawa: [
                f"{zaokraglij_ciezar(tm_lawa * p)} kg x {r} powt."
                for p, r in zip(procenty, powtorzenia)
            ],
            t("exercise_barbell_row"): ["4 serie po 6-8 powtórzeń"],
            t("exercise_dips"): ["3 serie x max powtórzeń"],
            t("exercise_face_pulls"): ["4 serie po 12-15 powtórzeń"],
            t("exercise_lat_raises"): ["3 serie po 12-15 powtórzeń"]
        },
        t("day_3_title"): {
            cwiczenie_ciag: [
                f"{zaokraglij_ciezar(tm_ciag * p)} kg x {r} powt."
                for p, r in zip(procenty, powtorzenia)
            ],
            t("exercise_rdl"): ["3 serie po 8-12 powtórzeń"],
            t("exercise_hyperextensions"): ["3 serie x max powtórzeń"],
            t("exercise_arm_superseries"): [
                t("arm_ss_1a") + ": 3 serie po 8-10 powtórzeń",
                t("arm_ss_1b") + ": 3 serie po 10-12 powtórzeń"
            ]
        }
    }
    return plan

def oblicz_nowy_1rm(ciezar: float, powtorzenia: int) -> float:
    """Oblicza szacowany nowy 1RM na podstawie formuły Epleya."""
    if powtorzenia <= 0:
        return ciezar
    if powtorzenia == 1:
        return ciezar
    return ciezar * (1 + powtorzenia / 30)

def generuj_feedback_ai(powtorzenia_cel: int, wykonane_powtorzenia: int, rpe: float, t) -> str:
    """Generuje spersonalizowany feedback na podstawie wyników AMRAP i RPE."""
    # Analiza wyników i generowanie komentarza
    if wykonane_powtorzenia < powtorzenia_cel:
        if rpe >= 9:
            return t("feedback_heavy_day")
        else:
            return t("feedback_missed_goal")

    nadwyzka = wykonane_powtorzenia - powtorzenia_cel

    if nadwyzka >= 5:  # Duży sukces
        if rpe <= 8:
            return t("feedback_huge_success_low_rpe").format(reps=wykonane_powtorzenia, rpe=rpe)
        else:
            return t("feedback_huge_success_high_rpe").format(reps=wykonane_powtorzenia)
    elif nadwyzka >= 2:  # Solidny progres
        if rpe <= 8:
            return t("feedback_solid_progress_low_rpe").format(reps=wykonane_powtorzenia, rpe=rpe)
        else:
            return t("feedback_solid_progress_high_rpe").format(reps=wykonane_powtorzenia)
    else:  # Zgodnie z planem
        if rpe < 9:
            return t("feedback_on_track_low_rpe")
        else:
            return t("feedback_on_track_high_rpe")

def plan_to_html(plan_data: dict, title: str, t) -> str:
    """Generuje estetyczny plik HTML z planem treningowym."""
    html = f"""
    <html>
    <head>
        <title>{title}</title>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
            body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; line-height: 1.6; color: #333; max-width: 1000px; margin: 20px auto; padding: 0 15px; }}
            h1, h2 {{ color: #1E88E5; border-bottom: 2px solid #1E88E5; padding-bottom: 5px; }}
            .container {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px; }}
            .day-card {{ border: 1px solid #ddd; border-radius: 8px; padding: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
            .exercise {{ margin-bottom: 15px; }}
            .exercise-name {{ font-weight: bold; font-size: 1.1em; }}
            .sets {{ list-style-type: none; padding-left: 20px; margin-top: 5px; }}
            li {{ margin-bottom: 5px; }}
        </style>
    </head>
    <body>
        <h1>{title}</h1>
        <div class="container">
    """
    for i, (dzien, cwiczenia) in enumerate(plan_data.items()):
        html += f"<div class='day-card'><h2>{dzien}</h2>"
        for cwiczenie, serie in cwiczenia.items():
            html += f"<div class='exercise'><div class='exercise-name'>{cwiczenie}</div><ul class='sets'>"
            for s in serie:
                html += f"<li>- {s}</li>"
            html += "</ul></div>"
        html += "</div>"
    html += "</div></body></html>"
    return html

# --- PERSISTENCE ---
DATA_FILE = "workout_data.json"

# Helper for JSON serialization of datetime objects
class DateTimeEncoder(json.JSONEncoder):
    def default(self, o):
        if isinstance(o, datetime):
            return o.isoformat()
        return json.JSONEncoder.default(self, o)

def save_state():
    """Saves the entire session state to a JSON file."""
    if 'krok' not in st.session_state:
        return  # Avoid saving an empty state on first load
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        state_to_save = {k: v for k, v in st.session_state.items()}
        json.dump(state_to_save, f, ensure_ascii=False, indent=4, cls=DateTimeEncoder)

def load_state():
    """Loads the state from a JSON file into the session state."""
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
            # Convert date strings back to datetime objects
            for item in data.get('history', []): item['data'] = datetime.fromisoformat(item['data'])
            for item in data.get('body_measurements', []): item['data'] = datetime.fromisoformat(item['data'])
            for item in data.get('plan_history', []): item['data'] = datetime.fromisoformat(item['data'])
            for item in data.get('log_treningu', []): item['data'] = datetime.fromisoformat(item['data'])
            # Load data into session state, but only if it's not already there
            for key, value in data.items():
                if key not in st.session_state:
                    st.session_state[key] = value
    except (FileNotFoundError, json.JSONDecodeError):
        pass # If file doesn't exist or is empty, start with a fresh state

# --- Interfejs użytkownika Streamlit ---


# Inicjalizacja stanu sesji, aby aplikacja "pamiętała" postępy
if 'krok' not in st.session_state:
    st.session_state.krok = "wprowadz_maxy"
if 'aktualny_tydzien' not in st.session_state:
    st.session_state.aktualny_tydzien = 1
if 'amrap_wyniki' not in st.session_state:
    st.session_state.amrap_wyniki = {}
if 'feedback' not in st.session_state:
    st.session_state.feedback = None
if 'maxy' not in st.session_state:
    st.session_state.maxy = {}
if 'history' not in st.session_state:
    st.session_state.history = [] # Historia wyników AMRAP
if 'body_measurements' not in st.session_state:
    st.session_state.body_measurements = [] # Historia pomiarów ciała
if 'cycle_number' not in st.session_state:
    st.session_state.cycle_number = 1
if 'plan_history' not in st.session_state:
    st.session_state.plan_history = [] # Historia wszystkich planów
if 'dni_ukonczone' not in st.session_state:
    st.session_state.dni_ukonczone = [] # Ukończone dni w danym tygodniu
if 'log_treningu' not in st.session_state:
    st.session_state.log_treningu = [] # Dziennik wszystkich ukończonych treningów
if 'lang' not in st.session_state:
    st.session_state.lang = 'en' # Domyślny język

# Load state from file at the beginning of the script
load_state()

# --- Language Selector & Translator ---
def on_lang_change():
    save_state()

st.sidebar.radio(
    "Language / Język",
    options=['en', 'pl'],
    format_func=lambda x: "English" if x == 'en' else "Polski",
    key='lang',
    on_change=on_lang_change
)

def t(key):
    return LANGUAGES[st.session_state.lang].get(key, key)

st.set_page_config(page_title=t("title"), layout="wide")
st.title(t("title"))


# --- EKRAN STARTOWY ---
# --- KROK 1: WPROWADZANIE MAKSÓW ---
if st.session_state.krok == "wprowadz_maxy":
    st.header(t("welcome_header"))
    st.write(t("welcome_subheader"))
    
    with st.form("max_form"):
        col1, col2, col3 = st.columns(3)
        with col1:
            siad = st.number_input(f'{t("squat")} (1RM w kg)', min_value=20.0, value=140.0, step=2.5)
        with col2:
            lawa = st.number_input(f'{t("bench_press")} (1RM w kg)', min_value=20.0, value=100.0, step=2.5)
        with col3:
            ciag = st.number_input(f'{t("deadlift")} (1RM w kg)', min_value=20.0, value=180.0, step=2.5)
        
        submitted = st.form_submit_button(t("start_cycle_button"), use_container_width=True)
        if submitted:
            st.session_state.maxy = {"siad": siad, "lawa": lawa, "ciag": ciag}
            st.session_state.krok = "trening"
            st.session_state.aktualny_tydzien = 1
            st.session_state.cycle_number = 1
            # Resetowanie stanów
            st.session_state.amrap_wyniki = {}
            st.session_state.feedback = None
            st.session_state.history = []
            st.session_state.body_measurements = []
            st.session_state.plan_history = []
            st.session_state.dni_ukonczone = []
            st.session_state.log_treningu = []
            save_state()
            st.rerun()

# --- GŁÓWNY EKRAN APLIKACJI (PO WPROWADZENIU MAKSÓW) ---
elif st.session_state.krok == "trening":
    # Definicja zakładek
    tab1, tab2, tab3 = st.tabs([t("tab_plan"), t("tab_stats"), t("tab_history")])

    # --- Pasek boczny z informacjami ---
    tydzien = st.session_state.aktualny_tydzien
    maxy = st.session_state.maxy

    st.sidebar.header(t("current_maxes_header"))
    st.sidebar.write(f"{t('squat')}: **{maxy['siad']} kg**")
    st.sidebar.write(f"{t('bench_press')}: **{maxy['lawa']} kg**")
    st.sidebar.write(f"{t('deadlift')}: **{maxy['ciag']} kg**")
    st.sidebar.divider()
    if st.sidebar.button(t("reset_button")):
        lang_to_preserve = st.session_state.get('lang', 'en')
        st.session_state.clear()
        st.session_state.lang = lang_to_preserve
        st.session_state.krok = "wprowadz_maxy"
        save_state()
        st.rerun()

    # --- ZAKŁADKA 1: PLAN TRENINGOWY ---
    with tab1:
        # --- WIDOK PO ZAKOŃCZENIU CYKLU ---
        if tydzien > 4:
            st.header(t("cycle_end_header").format(cycle_num=st.session_state.cycle_number))
            st.write(t("cycle_end_subheader"))

            # Sprawdzanie, czy cykl był udany
            cykl_udany = True
            for t in range(1, 4):
                if t not in st.session_state.amrap_wyniki:
                    cykl_udany = False
                    break
                for boj in ["siad", "lawa", "ciag"]:
                    cel = int(CYKL_PROCENTY[t]['powtorzenia'][-1].split('+')[0])
                    wykonane = st.session_state.amrap_wyniki[t][boj]['powtorzenia']
                    if wykonane < cel:
                        cykl_udany = False
                        break
            
            if cykl_udany:
                st.success(t("cycle_success_header"))
                st.write(t("cycle_success_subheader"))
                
                # --- DYNAMIC PROGRESSION BASED ON BEST E1RM ---
                nowe_maxy = {}
                for boj_key in ["siad", "lawa", "ciag"]:
                    nowe_maxy[boj_key] = maxy[boj_key]

                if st.session_state.history:
                    df_hist = pd.DataFrame(st.session_state.history)
                    cycle_hist = df_hist[df_hist['cykl'] == st.session_state.cycle_number]
                    if not cycle_hist.empty:
                        for boj_key in ["siad", "lawa", "ciag"]:
                            boj_hist = cycle_hist[cycle_hist['boj'] == boj_key]
                            if not boj_hist.empty:
                                max_e1rm = boj_hist['e1rm'].max()
                                nowe_maxy[boj_key] = max(maxy[boj_key], max_e1rm)
                
                final_maxy = {
                    "siad": zaokraglij_ciezar(nowe_maxy["siad"]),
                    "lawa": zaokraglij_ciezar(nowe_maxy["lawa"]),
                    "ciag": zaokraglij_ciezar(nowe_maxy["ciag"]),
                }

                col1, col2, col3 = st.columns(3)
                col1.metric(t("new_squat_max"), f"{final_maxy['siad']} kg", f"{final_maxy['siad'] - maxy['siad']:.1f} kg")
                col2.metric(t("new_bench_max"), f"{final_maxy['lawa']} kg", f"{final_maxy['lawa'] - maxy['lawa']:.1f} kg")
                col3.metric(t("new_deadlift_max"), f"{final_maxy['ciag']} kg", f"{final_maxy['ciag'] - maxy['ciag']:.1f} kg")

                if st.button(t("start_new_cycle_button"), use_container_width=True):
                    st.session_state.maxy = final_maxy
                    st.session_state.aktualny_tydzien = 1
                    st.session_state.cycle_number += 1
                    st.session_state.amrap_wyniki = {}
                    st.session_state.feedback = None
                    st.session_state.dni_ukonczone = []
                    save_state()
                    st.rerun()
            else:
                st.warning(t("cycle_fail_header"))
                st.write(t("cycle_fail_subheader"))
                st.write(t("cycle_fail_suggestion"))
                if st.button(t("repeat_cycle_button"), use_container_width=True):
                    st.session_state.aktualny_tydzien = 1
                    st.session_state.cycle_number += 1
                    st.session_state.amrap_wyniki = {}
                    st.session_state.feedback = None
                    st.session_state.dni_ukonczone = []
                    save_state()
                    st.rerun()

        # --- WIDOK TRENINGU W TRAKCIE CYKLU ---
        else:
            reps_scheme = CYKL_PROCENTY[tydzien]['powtorzenia'][-1].replace('+ (AMRAP)', 'x3')
            week_title_str = t("week_title_format").format(week_num=tydzien, reps_scheme=reps_scheme) if tydzien < 4 else t("deload_week_title").format(week_num=tydzien)
            
            st.header(t("cycle_header").format(cycle_num=st.session_state.cycle_number, week_title=week_title_str))

            if st.session_state.feedback:
                st.subheader(t("ai_feedback_header"))
                for boj, tekst in st.session_state.feedback.items():
                    st.info(f"**{t(boj).capitalize()}:** {tekst}")
                st.session_state.feedback = None
                st.divider()

            # Zapis planu do historii (jeśli jeszcze go tam nie ma)
            is_in_history = any(
                h['cykl'] == st.session_state.cycle_number and h['tydzien'] == tydzien
                for h in st.session_state.plan_history
            )
            if not is_in_history:
                st.session_state.plan_history.append({
                    "cykl": st.session_state.cycle_number,
                    "tydzien": tydzien,
                    "plan": generuj_plan_dla_tygodnia(maxy["siad"], maxy["lawa"], maxy["ciag"], tydzien, t),
                    "data": datetime.now()
                })

            plan_tygodniowy = generuj_plan_dla_tygodnia(maxy["siad"], maxy["lawa"], maxy["ciag"], tydzien, t)

            dni_treningowe = list(plan_tygodniowy.keys())
            kolumny = st.columns(len(dni_treningowe))

            for i, dzien in enumerate(dni_treningowe):
                with kolumny[i]:
                    is_done = dzien in st.session_state.get('dni_ukonczone', [])
                    with st.container(border=True):
                        st.subheader(f"{dzien} {'✅' if is_done else ''}")
                        st.divider()
                        for cwiczenie, serie in plan_tygodniowy[dzien].items():
                            st.markdown(f"**{cwiczenie}**")
                            for s in serie:
                                st.markdown(f"- {s}")
                            st.markdown("---")
                        
                        if not is_done:
                            if st.button(t("mark_as_done_button"), key=f"done_{dzien}", use_container_width=True):
                                st.session_state.dni_ukonczone.append(dzien)
                                st.session_state.log_treningu.append({
                                    "data": datetime.now(),
                                    "cykl": st.session_state.cycle_number,
                                    "tydzien": tydzien,
                                    "dzien_treningowy": dzien
                                })
                                st.toast(t("toast_workout_saved").format(workout_name=dzien))
                                save_state()
                                st.rerun()


            # Sekcja eksportu
            st.divider()
            st.subheader(t("export_header"))

            # Eksport do HTML (do druku/PDF)
            html = plan_to_html(plan_tygodniowy, week_title_str, t)
            st.download_button(
               t("download_button"), html, f"plan_cykl_{st.session_state.cycle_number}_tydzien_{tydzien}.html",
               "text/html", key='download-html', use_container_width=True
            )

            # Formularz feedbacku
            if tydzien < 4:
                st.divider()
                st.header(t("feedback_form_header"))
                st.write(t("feedback_form_subheader"))

                schemat = CYKL_PROCENTY[tydzien]
                procent_amrap = schemat["procenty"][-1]
                cel_powtorzen = int(schemat["powtorzenia"][-1].split('+')[0])

                with st.form(f"amrap_form_tydzien_{tydzien}"):
                    k1, k2, k3 = st.columns(3)
                    with k1:
                        st.subheader(t("squat"))
                        ciezar_siad = zaokraglij_ciezar(oblicz_ciezar_treningowy(maxy['siad']) * procent_amrap)
                        amrap_siad = st.number_input(t("reps_with_weight_label").format(weight=ciezar_siad), min_value=0, step=1, key="amrap_s")
                        rpe_siad = st.slider(t("rpe_label"), 1.0, 10.0, 8.0, 0.5, key="rpe_s")
                    with k2:
                        st.subheader(t("bench_press"))
                        ciezar_lawa = zaokraglij_ciezar(oblicz_ciezar_treningowy(maxy['lawa']) * procent_amrap)
                        amrap_lawa = st.number_input(t("reps_with_weight_label").format(weight=ciezar_lawa), min_value=0, step=1, key="amrap_l")
                        rpe_lawa = st.slider(t("rpe_label"), 1.0, 10.0, 8.0, 0.5, key="rpe_l")
                    with k3:
                        st.subheader(t("deadlift"))
                        ciezar_ciag = zaokraglij_ciezar(oblicz_ciezar_treningowy(maxy['ciag']) * procent_amrap)
                        amrap_ciag = st.number_input(t("reps_with_weight_label").format(weight=ciezar_ciag), min_value=0, step=1, key="amrap_c")
                        rpe_ciag = st.slider(t("rpe_label"), 1.0, 10.0, 8.0, 0.5, key="rpe_c")

                    submitted = st.form_submit_button(t("submit_feedback_button"), use_container_width=True)
                    if submitted:
                        wyniki_amrap = {
                            "siad": {"ciezar": ciezar_siad, "powtorzenia": amrap_siad, "rpe": rpe_siad},
                            "lawa": {"ciezar": ciezar_lawa, "powtorzenia": amrap_lawa, "rpe": rpe_lawa},
                            "ciag": {"ciezar": ciezar_ciag, "powtorzenia": amrap_ciag, "rpe": rpe_ciag},
                        }
                        st.session_state.amrap_wyniki[tydzien] = wyniki_amrap
                        st.session_state.feedback = {
                            "siad": generuj_feedback_ai(cel_powtorzen, amrap_siad, rpe_siad, t),
                            "lawa": generuj_feedback_ai(cel_powtorzen, amrap_lawa, rpe_lawa, t),
                            "ciag": generuj_feedback_ai(cel_powtorzen, amrap_ciag, rpe_ciag, t),
                        }
                        # Zapis do historii
                        for boj, dane in wyniki_amrap.items():
                            st.session_state.history.append({
                                "data": datetime.now(),
                                "cykl": st.session_state.cycle_number,
                                "tydzien": tydzien,
                                "boj": boj,
                                "ciezar": dane["ciezar"],
                                "powtorzenia": dane["powtorzenia"],
                                "rpe": dane["rpe"],
                                "e1rm": zaokraglij_ciezar(oblicz_nowy_1rm(dane["ciezar"], dane["powtorzenia"])),
                                "type": "amrap"
                            })
                        
                        st.session_state.dni_ukonczone = []
                        st.session_state.aktualny_tydzien += 1
                        save_state()
                        st.rerun()
            else: # Tydzień Deload
                st.divider()
                if st.button(t("end_deload_button"), use_container_width=True):
                    st.session_state.dni_ukonczone = []
                    st.session_state.aktualny_tydzien += 1
                    save_state()
                    st.rerun()

    # --- ZAKŁADKA 2: PROGRES I STATYSTYKI ---
    with tab2:
        st.header(t("stats_header"))

        # --- Sekcja pomiarów ciała ---
        with st.expander(t("body_measurements_header"), expanded=True):
            with st.form("body_form"):
                c1, c2 = st.columns(2)
                waga = c1.number_input(t("current_weight_label"), min_value=30.0, step=0.1, format="%.1f")
                pomiary_dodatkowe = c2.text_input(t("other_measurements_label"))
                
                submitted = st.form_submit_button(t("save_measurement_button"))
                if submitted and waga > 0:
                    st.session_state.body_measurements.append({
                        "data": datetime.now(),
                        "waga": waga,
                        "inne": pomiary_dodatkowe
                    })
                    st.success(t("measurement_saved_toast"))
                    save_state()
            
            if st.session_state.body_measurements:
                df_pomiary = pd.DataFrame(st.session_state.body_measurements).sort_values("data", ascending=False)
                df_pomiary['data'] = df_pomiary['data'].dt.strftime('%Y-%m-%d')
                st.write(t("measurements_history_header"))
                st.dataframe(df_pomiary, use_container_width=True)

                st.write(t("weight_chart_header"))
                df_chart = df_pomiary.rename(columns={"data": t("df_col_date"), "waga": t("df_col_weight")}).set_index(t("df_col_date"))
                st.line_chart(df_chart[t("df_col_weight")])

        # --- Log Single Workout ---
        with st.expander(t("log_single_workout_header"), expanded=False):
            with st.form("log_workout_form"):
                c1, c2, c3, c4 = st.columns(4)
                lift_options = {
                    t("squat"): "siad",
                    t("bench_press"): "lawa",
                    t("deadlift"): "ciag"
                }
                lift_display = c1.selectbox(t("df_col_lift"), options=list(lift_options.keys()))
                weight = c2.number_input(t("df_col_load") + " (kg)", min_value=20.0, step=2.5, key="custom_weight")
                reps = c3.number_input(t("df_col_reps"), min_value=1, step=1, key="custom_reps")
                rpe = c4.slider(t("rpe_label"), 1.0, 10.0, 8.0, 0.5, key="custom_rpe")

                submitted = st.form_submit_button(t("log_workout_button"))
                if submitted:
                    lift_key = lift_options[lift_display]
                    
                    e1rm = zaokraglij_ciezar(oblicz_nowy_1rm(weight, reps))
                    st.session_state.history.append({
                        "data": datetime.now(), "cykl": st.session_state.cycle_number,
                        "tydzien": st.session_state.aktualny_tydzien if st.session_state.aktualny_tydzien <= 4 else "N/A",
                        "boj": lift_key, "ciezar": weight, "powtorzenia": reps, "rpe": rpe, "e1rm": e1rm,
                        "type": "custom"
                    })
                    st.success(t("single_workout_logged_toast").format(lift=lift_display, weight=weight, reps=reps))
                    save_state()
                    st.rerun()

        # --- Sekcja statystyk treningowych ---
        with st.expander(t("training_stats_header"), expanded=True):
            if not st.session_state.history:
                st.info(t("no_history_info"))
            else:
                df_historia = pd.DataFrame(st.session_state.history)
                
                st.write(t("e1rm_chart_header"))
                df_pivot = df_historia.pivot_table(index='data', columns='boj', values='e1rm', aggfunc='first').ffill()
                df_pivot.columns = [t(col) for col in df_pivot.columns]
                st.line_chart(df_pivot)

                st.write(t("amrap_history_header"))
                df_display = df_historia.copy()
                df_display['data'] = df_display['data'].dt.strftime('%Y-%m-%d %H:%M')
                df_display['boj'] = df_display['boj'].apply(t)
                df_display.fillna({'type': 'amrap'}, inplace=True)
                df_display['type'] = df_display['type'].apply(t)
                df_display.columns = [t('df_col_date'), t('df_col_cycle'), t('df_col_week'), t('df_col_lift'), t('df_col_load'), t('df_col_reps'), 'RPE', t('df_col_e1rm'), t('df_col_type')]
                st.dataframe(df_display.sort_values(t('df_col_date'), ascending=False), use_container_width=True)

        # --- Sekcja dziennika treningów ---
        with st.expander(t("completed_workouts_log_header"), expanded=False):
            if not st.session_state.get('log_treningu'):
                st.info(t("no_completed_workouts_info"))
            else:
                df_log = pd.DataFrame(st.session_state.log_treningu).sort_values("data", ascending=False)
                df_log['data'] = df_log['data'].dt.strftime('%Y-%m-%d %H:%M')
                df_log['dzien_treningowy'] = df_log['dzien_treningowy'].apply(t)
                df_log.columns = [t('df_col_date'), t('df_col_cycle'), t('df_col_week'), t('df_col_workout_day')]
                st.dataframe(df_log, use_container_width=True)


    # --- ZAKŁADKA 3: HISTORIA PLANÓW ---
    with tab3:
        st.header(t("plan_history_header"))
        if not st.session_state.plan_history:
            st.info(t("no_plan_history_info"))
        else:
            # Iteracja w odwrotnej kolejności, aby pokazać najnowsze na górze
            for history_item in reversed(st.session_state.plan_history):
                cykl = history_item['cykl']
                tydzien_hist = history_item['tydzien']
                plan_hist = history_item['plan']
                data_hist = history_item['data'].strftime('%Y-%m-%d')
                
                expander_title = t("plan_history_expander_title").format(cykl=cykl, tydzien_hist=tydzien_hist, data_hist=data_hist)
                with st.expander(expander_title):
                    dni_treningowe_hist = list(plan_hist.keys())
                    kolumny_hist = st.columns(len(dni_treningowe_hist))

                    for i, dzien in enumerate(dni_treningowe_hist):
                        with kolumny_hist[i]:
                            st.subheader(dzien)
                            for cwiczenie, serie in plan_hist[dzien].items():
                                st.markdown(f"**{cwiczenie}**")
                                for s in serie:
                                    st.markdown(f"- {s}")