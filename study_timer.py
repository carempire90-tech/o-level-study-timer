"""O Level Study Timer - a simple Pomodoro timer for students.

Run: python3 study_timer.py
"""
import time


def countdown(minutes, label):
    seconds = minutes * 60
    print(f"\n{label}: {minutes} minutes. Stay focused!")
    try:
        while seconds > 0:
            mins, secs = divmod(seconds, 60)
            print(f"\r{mins:02d}:{secs:02d} remaining", end="", flush=True)
            time.sleep(1)
            seconds -= 1
    except KeyboardInterrupt:
        print("\nStopped early.")
        return False
    print(f"\r{label} done!          ")
    return True


def main():
    subject = input("Which subject are you studying? ").strip() or "Study"
    rounds = 0
    while True:
        if not countdown(25, f"{subject} focus"):
            break
        rounds += 1
        print(f"Rounds finished today: {rounds}")
        again = input("Take a 5-minute break and continue? (y/n) ").strip().lower()
        if again != "y":
            break
        if not countdown(5, "Break"):
            break
    print(f"Great work. Total focus rounds: {rounds}")


if __name__ == "__main__":
    main()
