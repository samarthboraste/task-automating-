import tkinter as tk
from tkinter import Entry, Label, Button
import webbrowser

root = tk.Tk()
root.geometry("700x800")
root.title("Your AI Assistant")

root.configure(bg='#1e1e2f')

def search_youtube():
    query = entry.get()
    url = f"https://www.youtube.com/results?search_query={query}"
    webbrowser.open(url)
    
def search_google():
    query = entry.get()
    url = f"https://www.google.com/search?q={query}"
    webbrowser.open(url)
    
def search_instagram():
    Username = entry.get().replace('@', '')
    url = f"https://www.instagram.com/{Username}/"
    webbrowser.open(url)

# UI
Label(root, text="Enter your command:",
      font=("Helvetica", 18, "bold"),
      bg='#1e1e2f', fg='white').pack(pady=20)

entry = Entry(root, width=40,
              font=("Arial", 16),
              justify="center")
entry.pack(pady=20, ipady=10)

Button(root, text="Search on Youtube",
       font=("Arial", 14, "bold"),
       width=25, height=2,
       bg="#FF0000", fg="white",
       command=search_youtube).pack(pady=15)

Button(root, text="Search on Google",
       font=("Arial", 14, "bold"),
       width=25, height=2,
       bg="#4285F4", fg="white",
       command=search_google).pack(pady=15)

Button(root, text="Search on Instagram",
       font=("Arial", 14, "bold"),
       width=25, height=2,
       bg="#E1306C", fg="white",
       command=search_instagram).pack(pady=15)

root.mainloop()