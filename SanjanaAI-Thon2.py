import random

# ------------------------------
# Step 1: Add study content
# ------------------------------
study_material = """
Python is a programming language.
It is widely used for web development, data science, and automation.
AI stands for Artificial Intelligence.
AI can be used in chatbots, recommendation systems, and self-driving cars.
"""

# ------------------------------
# Step 2: Generate simple quiz
# ------------------------------
def generate_quiz(text):
    questions = []
    lines = text.strip().split("\n")
    for line in lines:
        if " is " in line:  # simple fact-based question
            parts = line.split(" is ")
            question = f"What is {parts[0]}?"
            answer = parts[1].replace(".", "").strip()
            questions.append((question, answer))
    return questions

# ------------------------------
# Step 3: Run quiz and track score
# ------------------------------
def run_quiz(questions):
    score = 0
    for q, a in questions:
        user_ans = input(f"\n❓ {q}\nYour answer: ")
        if user_ans.lower() == a.lower():
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong! Correct answer: {a}")
    return score

# ------------------------------
# Step 4: AI-style recommendation
# ------------------------------
def give_recommendations(score, total):
    print("\n📊 Your Score:", score, "/", total)
    if score == total:
        print("🎉 Excellent! You mastered this topic. Try harder materials next.")
    elif score >= total / 2:
        print("👍 Good work! Revise weak areas and practice more questions.")
    else:
        print("📘 You need more practice. Focus on revising basics before moving on.")

# ------------------------------
# Main Program
# ------------------------------
if __name__ == "__main__":
    print("📚 Adaptive Learning Platform\n")
    
    # Generate quiz
    quiz = generate_quiz(study_material)
    
    # Run quiz
    total_q = len(quiz)
    score = run_quiz(quiz)
    
    # Show recommendations
    give_recommendations(score, total_q)
