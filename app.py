from tkinter import *
from tkinter.messagebox import *
from tkinter.scrolledtext import *
import time

time.sleep(1)  # delay between calls

from pymongo import MongoClient
from google import genai   # ✅ Gemini

# 👉 ADD YOUR GEMINI API KEY
client = genai.Client(api_key="AIzaSyCVeF4z6qCBocFXUQK_rVKSSa8ceQxSi_4")



root = Tk()
root.title("AI Doubt App")
root.geometry("800x600+300+50")
f = ("Calibri", 20, "bold")
root.config(bg="orange")

# ---------------- AI FUNCTION ----------------

def get_ai_reply(user_doubt):
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",   # ✅ updated model
            contents=user_doubt
        )
        return response.text
    except Exception as e:
        print("Gemini Error:", e)
        return "Error getting AI response"
# ---------------- SAVE FUNCTION ----------------
def save():
    con = None
    try:
        con = MongoClient("localhost", 27017)
        db = con["doubt_23july24"]
        coll = db["Students"]

        name = ent_name.get().strip()
        phone = ent_phone.get().strip()   # ✅ safer
        doubt = st_doubt.get(1.0, END).strip()

        if name == "" or phone == "" or doubt == "":
            showerror("Error", "All fields are required")
            return

        # 👉 AI reply
        reply = get_ai_reply(doubt)

        # 👉 Save to DB
        record = {
            "name": name,
            "phone": phone,
            "doubt": doubt,
            "reply": reply
        }
        coll.insert_one(record)

        # 👉 Show reply
        st_reply.delete(1.0, END)
        st_reply.insert(END, reply)

        showinfo("Success", "AI replied successfully!")

        # Clear fields
        ent_name.delete(0, END)
        ent_phone.delete(0, END)
        st_doubt.delete(1.0, END)
        ent_name.focus()

    except Exception as e:
        print("DB Error:", e)
        showerror("Error", str(e))

    finally:
        if con is not None:
            con.close()

# ---------------- UI ----------------

Label(root, text="AI Doubt Solver", font=("Calibri", 30, "bold"), bg="purple", fg="white").pack(pady=10)

Label(root, text="Enter Name", font=f, bg="orange").pack()
ent_name = Entry(root, font=f, width=30)
ent_name.pack(pady=5)

Label(root, text="Enter Phone", font=f, bg="orange").pack()
ent_phone = Entry(root, font=f, width=30)
ent_phone.pack(pady=5)

Label(root, text="Ask your Doubt", font=f, bg="orange").pack()
st_doubt = ScrolledText(root, font=("Calibri", 14), width=50, height=5)
st_doubt.pack(pady=10)

Button(root, text="Get AI Reply", font=f, command=save, bg="green").pack(pady=10)

Label(root, text="AI Reply", font=f, bg="orange").pack()
st_reply = ScrolledText(root, font=("Calibri", 14), width=50, height=8)
st_reply.pack(pady=10)

root.mainloop()