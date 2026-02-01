import tkinter as tk
import mysql.connector

# ---------------- MYSQL ----------------
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="placeprep_db"
)
cursor = db.cursor()

# ---------------- WINDOW ----------------
root = tk.Tk()
root.title("Placement Preparation Bot")
root.state('zoomed')
root.configure(bg="#ECE5DD")

# ---------------- GLOBAL ----------------
username = ""
mode = None
index = 0
score = 0

# ---------------- DATA ----------------
aptitude_qs = [
    ("A train runs at 60 km/hr. Distance in 1 sec?", "16.66"),
    ("25% of 200?", "50"),
    ("Average of 10 and 20?", "15"),
    ("SI of 1000 at 10% for 1 year?", "100"),
    ("LCM of 4 and 6?", "12"),
    ("Square of 12?", "144"),
    ("Cube of 3?", "27"),
    ("10% of 50?", "5"),
    ("1 km in meters?", "1000"),
    ("Perimeter of square side 4?", "16"),
    ("Area of rectangle 5x4?", "20"),
    ("Even number after 9?", "10"),
    ("Ratio 2:4 simplified?", "1:2"),
    ("Value of pi?", "3.14"),
    ("Speed = distance / ?", "time")
]

technical_qs = [
    ("What is Python?", "High level interpreted language"),
    ("What is OOPS?", "Object oriented programming"),
    ("What is inheritance?", "Acquiring properties of parent class"),
    ("What is encapsulation?", "Binding data and methods"),
    ("What is polymorphism?", "Many forms"),
    ("What is list?", "Mutable ordered collection"),
    ("What is tuple?", "Immutable collection"),
    ("What is DBMS?", "Database management system"),
    ("Primary key?", "Unique identifier"),
    ("What is OS?", "Manages hardware"),
    ("What is process?", "Program in execution"),
    ("What is thread?", "Lightweight process"),
    ("What is RAM?", "Volatile memory"),
    ("Compiler?", "Converts source code"),
    ("Interpreter?", "Executes line by line")
]

mock_qs = [
    ("10% of 200?", ["10","20","30","40"], "20"),
    ("Python function keyword?", ["fun","def","define","func"], "def"),
    ("Which is mutable?", ["tuple","string","list","int"], "list"),
    ("OOPS concept?", ["Loop","Encapsulation","Syntax","Compiler"], "Encapsulation"),
    ("Index starts from?", ["0","1","-1","None"], "0"),
    ("Known iteration loop?", ["while","for","do","repeat"], "for"),
    ("Python extension?", [".pt",".py",".pyt",".python"], ".py"),
    ("Stop loop?", ["exit","break","stop","end"], "break"),
    ("Comparison operator?", ["=","+","==","*"], "=="),
    ("Ordered data?", ["unordered","fixed","ordered","constant"], "ordered"),
    ("Inheritance keyword?", ["extends","inherits","super","class"], "extends"),
    ("Not OOPS?", ["Class","Object","Loop","Encapsulation"], "Loop"),
    ("Primary key is?", ["null","duplicate","unique","optional"], "unique"),
    ("RAM type?", ["volatile","ROM","disk","permanent"], "volatile"),
    ("OS example?", ["HTML","Python","Windows","SQL"], "Windows")
]

hr_fresher = [
    "Tell me about yourself",
    "Why should we hire you?",
    "Your strengths?",
    "Your weakness?",
    "Career goal?",
    "Handle pressure?",
    "Why this company?",
    "Relocation?",
    "Failure handling?",
    "Motivation?",
    "Team player?",
    "Time management?",
    "Company knowledge?",
    "5 year goal?",
    "Any questions?"
]

hr_experienced = [
    "Why job change?",
    "Explain last role",
    "Biggest challenge?",
    "Deadline handling?",
    "Conflict handling?",
    "Leadership experience?",
    "Reason for switch?",
    "Upskilling?",
    "Pressure handling?",
    "Best achievement?",
    "Failure learned?",
    "Team handling?",
    "Why hire you?",
    "Role expectation?",
    "5 year plan?"
]

# ---------------- UI ----------------
welcome = tk.Frame(root, bg="#ECE5DD")
welcome.pack(expand=True)

tk.Label(welcome, text="Placement Preparation Bot 🤖",
         font=("Arial", 24, "bold"), bg="#ECE5DD").pack(pady=40)

tk.Label(welcome, text="Your Smart Placement Assistant",
         font=("Arial", 14), bg="#ECE5DD").pack(pady=10)

def start_app():
    welcome.pack_forget()
    chat_frame.pack(expand=True, fill=tk.BOTH)
    bot("Welcome! What is your name?")

tk.Button(welcome, text="Start Preparation",
          font=("Arial", 14), bg="#4CAF50", fg="white",
          padx=20, pady=10, command=start_app).pack(pady=40)

chat_frame = tk.Frame(root, bg="#ECE5DD")

chat = tk.Text(chat_frame, font=("Arial",12), wrap=tk.WORD)
chat.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)
chat.config(state=tk.DISABLED)

entry = tk.Entry(chat_frame, font=("Arial",12))
entry.pack(fill=tk.X, padx=10)

btn = tk.Button(chat_frame, text="Send")
btn.pack(pady=5)

mcq_frame = tk.Frame(chat_frame, bg="#ECE5DD")
mcq_frame.pack()

# ---------------- FUNCTIONS ----------------
def bot(msg):
    chat.config(state=tk.NORMAL)
    chat.insert(tk.END, "Bot 🤖: " + msg + "\n\n")
    chat.config(state=tk.DISABLED)
    chat.see(tk.END)

def user_msg(msg):
    chat.config(state=tk.NORMAL)
    chat.insert(tk.END, username + ": " + msg + "\n\n")
    chat.config(state=tk.DISABLED)
    chat.see(tk.END)

def clear_mcq():
    for w in mcq_frame.winfo_children():
        w.destroy()

def send():
    global username, mode, index, score

    msg = entry.get().strip()
    entry.delete(0, tk.END)
    if not msg: return

    if username == "":
        username = msg
        user_msg(msg)
        bot(f"Hi {username} 😊\nType: aptitude | technical | mock | hr fresher | hr experienced")
        return

    user_msg(msg)

    # ---- SWITCH ANYTIME ----
    if msg.lower() in ["aptitude","technical","mock","hr fresher","hr experienced"]:
        mode = msg.lower()
        index = 0
        score = 0
        clear_mcq()

    # ---- APTITUDE ----
    if mode == "aptitude":
        if index > 0:
            if msg.lower() == aptitude_qs[index-1][1].lower():
                bot("✅ Correct")
            else:
                bot("❌ Wrong. Correct: " + aptitude_qs[index-1][1])
        if index < len(aptitude_qs):
            bot(aptitude_qs[index][0])
            index += 1
        else:
            bot("Aptitude completed ✅")
            mode = None

    # ---- TECHNICAL ----
    elif mode == "technical":
        if index < len(technical_qs):
            q, ans = technical_qs[index]
            bot(q)
            bot("Concept: " + ans)
            index += 1
        else:
            bot("Technical completed ✅")
            mode = None

    # ---- MOCK ----
    elif mode == "mock":
        show_mock()

    # ---- HR ----
    elif mode == "hr fresher":
        hr_flow(hr_fresher)

    elif mode == "hr experienced":
        hr_flow(hr_experienced)

def hr_flow(data):
    global index, mode
    if index > 0:
        bot("👍 Good answer")
    if index < len(data):
        bot(data[index])
        index += 1
    else:
        bot("HR completed 👏")
        mode = None

def show_mock():
    global index
    clear_mcq()
    if index < len(mock_qs):
        q, opts, _ = mock_qs[index]
        bot(f"Mock Q{index+1}: {q}")
        for o in opts:
            tk.Button(mcq_frame, text=o, width=18,
                      command=lambda x=o: check_mock(x)).pack(pady=2)
    else:
        bot(f"Mock finished 🎯 Score: {score}/15")
        clear_mcq()

def check_mock(ans):
    global index, score
    correct = mock_qs[index][2]
    if ans == correct:
        bot("✅ Correct")
        score += 1
    else:
        bot("❌ Wrong. Correct: " + correct)
    index += 1
    show_mock()

btn.config(command=send)

root.mainloop()
