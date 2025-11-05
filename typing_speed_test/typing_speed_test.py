import time
import random

sentences = [
    "Python makes programming fun and simple.",
    "Typing speed improves with daily practice.",
    "Never stop learning new coding skills.",
    "Discipline beats motivation every single time.",
    "Great things take time and consistency."
]

def typing_test():
    print("⌨️ Welcome to the Python Typing Speed Test!\n")
    input("Press Enter to start...")

    test_sentence = random.choice(sentences)
    print("\n📝 Type this sentence exactly as shown:\n")
    print(f"👉 {test_sentence}\n")

    input("Press Enter when ready to start typing...")
    start_time = time.time()
    user_input = input("\n💬 Start typing here:\n")
    end_time = time.time()

    total_time = end_time - start_time
    words = len(user_input.split())
    wpm = round((words / total_time) * 60, 2)

    # Calculate accuracy
    correct_chars = sum(1 for i, c in enumerate(user_input) if i < len(test_sentence) and c == test_sentence[i])
    accuracy = round((correct_chars / len(test_sentence)) * 100, 2)

    print("\n⌛ Time Taken:", round(total_time, 2), "seconds")
    print("⚡ Typing Speed:", wpm, "WPM")
    print("🎯 Accuracy:", accuracy, "%")

    if accuracy > 90 and wpm > 40:
        print("🏆 Excellent! You're a typing ninja!")
    elif accuracy > 70:
        print("🔥 Good job! Keep practicing to get even faster.")
    else:
        print("💪 Don’t worry, practice makes perfect!")

if __name__ == "__main__":
    typing_test()
