import os
import requests
import time
from datetime import datetime, date
import pytz

local_tz = pytz.timezone("Europe/London")

# December 2026 - Farley Hill Jame Masjid (start times, 24-hour, UK local time)
TIMETABLE = {
    (2026, 12, 1): {"Fajr": "06:07", "Asr": "14:07", "Maghrib": "15:59", "Isha": "17:28"},
    (2026, 12, 2): {"Fajr": "06:08", "Asr": "14:07", "Maghrib": "15:59", "Isha": "17:28"},
    (2026, 12, 3): {"Fajr": "06:10", "Asr": "14:06", "Maghrib": "15:58", "Isha": "17:28"},
    (2026, 12, 4): {"Fajr": "06:11", "Asr": "14:06", "Maghrib": "15:58", "Isha": "17:27"},
    (2026, 12, 5): {"Fajr": "06:12", "Asr": "14:05", "Maghrib": "15:57", "Isha": "17:27"},
    (2026, 12, 6): {"Fajr": "06:13", "Asr": "14:05", "Maghrib": "15:57", "Isha": "17:27"},
    (2026, 12, 7): {"Fajr": "06:14", "Asr": "14:05", "Maghrib": "15:56", "Isha": "17:27"},
    (2026, 12, 8): {"Fajr": "06:15", "Asr": "14:05", "Maghrib": "15:56", "Isha": "17:27"},
    (2026, 12, 9): {"Fajr": "06:16", "Asr": "14:04", "Maghrib": "15:56", "Isha": "17:27"},
    (2026, 12, 10): {"Fajr": "06:17", "Asr": "14:04", "Maghrib": "15:56", "Isha": "17:27"},
    (2026, 12, 11): {"Fajr": "06:18", "Asr": "14:04", "Maghrib": "15:56", "Isha": "17:27"},
    (2026, 12, 12): {"Fajr": "06:19", "Asr": "14:04", "Maghrib": "15:56", "Isha": "17:27"},
    (2026, 12, 13): {"Fajr": "06:20", "Asr": "14:04", "Maghrib": "15:56", "Isha": "17:28"},
    (2026, 12, 14): {"Fajr": "06:21", "Asr": "14:04", "Maghrib": "15:56", "Isha": "17:28"},
    (2026, 12, 15): {"Fajr": "06:22", "Asr": "14:04", "Maghrib": "15:56", "Isha": "17:28"},
    (2026, 12, 16): {"Fajr": "06:22", "Asr": "14:05", "Maghrib": "15:56", "Isha": "17:29"},
    (2026, 12, 17): {"Fajr": "06:23", "Asr": "14:05", "Maghrib": "15:56", "Isha": "17:29"},
    (2026, 12, 18): {"Fajr": "06:23", "Asr": "14:05", "Maghrib": "15:57", "Isha": "17:30"},
    (2026, 12, 19): {"Fajr": "06:24", "Asr": "14:06", "Maghrib": "15:57", "Isha": "17:30"},
    (2026, 12, 20): {"Fajr": "06:25", "Asr": "14:06", "Maghrib": "15:57", "Isha": "17:31"},
    (2026, 12, 21): {"Fajr": "06:25", "Asr": "14:07", "Maghrib": "15:58", "Isha": "17:32"},
    (2026, 12, 22): {"Fajr": "06:26", "Asr": "14:07", "Maghrib": "15:58", "Isha": "17:32"},
    (2026, 12, 23): {"Fajr": "06:26", "Asr": "14:08", "Maghrib": "15:59", "Isha": "17:33"},
    (2026, 12, 24): {"Fajr": "06:27", "Asr": "14:08", "Maghrib": "16:00", "Isha": "17:33"},
    (2026, 12, 25): {"Fajr": "06:27", "Asr": "14:09", "Maghrib": "16:00", "Isha": "17:33"},
    (2026, 12, 26): {"Fajr": "06:27", "Asr": "14:10", "Maghrib": "16:01", "Isha": "17:34"},
    (2026, 12, 27): {"Fajr": "06:28", "Asr": "14:10", "Maghrib": "16:02", "Isha": "17:34"},
    (2026, 12, 28): {"Fajr": "06:28", "Asr": "14:11", "Maghrib": "16:03", "Isha": "17:35"},
    (2026, 12, 29): {"Fajr": "06:28", "Asr": "14:12", "Maghrib": "16:04", "Isha": "17:36"},
    (2026, 12, 30): {"Fajr": "06:28", "Asr": "14:13", "Maghrib": "16:05", "Isha": "17:36"},
    (2026, 12, 31): {"Fajr": "06:28", "Asr": "14:14", "Maghrib": "16:06", "Isha": "17:37"},
}

def get_todays_times():
    now = datetime.now(local_tz)
    key = (now.year, now.month, now.day)
    return TIMETABLE.get(key, None)

def trigger_voice_monkey(prayer_name, prayer_time):
    token = os.environ.get("VOICE_MONKEY_TOKEN")

    if not token:
        print("[WARN] VOICE_MONKEY_TOKEN secret not set")
        return

    device_id = "azanlutontrigger"

    try:
        url = f"https://api-v2.voicemonkey.io/trigger?token={token}&device={device_id}"
        resp = requests.get(url, timeout=10)
        print(f"[INFO] Voice Monkey triggered for {prayer_name} at {prayer_time}. Status: {resp.status_code}")
        if resp.status_code == 200:
            print(f"[SUCCESS] Azan should now play for {prayer_name}")
    except Exception as e:
        print(f"[ERROR] Voice Monkey failed: {e}")

def run():
    now = datetime.now(local_tz)

    # Manual dispatch for testing
    if os.environ.get("GITHUB_EVENT_NAME") == "workflow_dispatch":
        print("[INFO] Manual dispatch — testing Voice Monkey trigger")
        trigger_voice_monkey("Test", "now")
        return

    # Main loop
    prayers = ["Fajr", "Asr", "Maghrib", "Isha"]
    triggered_today = set()
    today = date.today()
    timings = get_todays_times()

    if timings:
        print(f"[INFO] Times for {today}: " + ", ".join(f"{p}={timings[p]}" for p in prayers))
    else:
        print(f"[WARN] No timetable found for {today}")
        return

    while True:
        now_local = datetime.now(local_tz)
        current_date = now_local.date()

        if current_date != today:
            today = current_date
            triggered_today.clear()
            timings = get_todays_times()
            if timings:
                print(f"[INFO] New day times: " + ", ".join(f"{p}={timings[p]}" for p in prayers))
            else:
                print(f"[WARN] No timetable for {today}")
                return

        if timings:
            current_time_str = now_local.strftime("%H:%M")
            for prayer in prayers:
                if current_time_str == timings[prayer] and prayer not in triggered_today:
                    print(f"[INFO] {prayer} at {timings[prayer]} — triggering Azan")
                    trigger_voice_monkey(prayer, timings[prayer])
                    triggered_today.add(prayer)
                    time.sleep(61)
                    break

        time.sleep(30)

if __name__ == "__main__":
    run()
