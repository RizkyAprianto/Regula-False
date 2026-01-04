import tkinter as tk
from tkinter import messagebox

def f(x, fungsi_str):
    """Evaluasi fungsi polynomial dari string"""
    try:
        return eval(fungsi_str, {"__builtins__": {}}, {'x': x, 'abs': abs})
    except:
        raise ValueError("Fungsi tidak valid!")

def regula_falsi(a, b, toleransi, max_iter, fungsi_str):
    """Metode Regula Falsi sesuai flowchart"""
    fa = f(a, fungsi_str)
    fb = f(b, fungsi_str)
    
    if fa * fb > 0:
        return None, "Error: Tidak ada akar dalam interval [a, b]"
    
    for iterasi in range(1, max_iter + 1):
        c = (a * fb - b * fa) / (fb - fa)
        fc = f(c, fungsi_str)
        
        if abs(fc) < toleransi:
            return c, f"Akar ditemukan: {c}\nIterasi: {iterasi}\nf(c) = {fc}"
        
        if fa * fc < 0:
            b, fb = c, fc
        else:
            a, fa = c, fc
    
    return c, f"Max iterasi tercapai ({max_iter})\nAproksimasi: {c}"

def hitung():
    try:
        # Validasi input kosong
        if not entry_a.get().strip():
            messagebox.showerror("Error", "Masukkan nilai a!")
            return
        if not entry_b.get().strip():
            messagebox.showerror("Error", "Masukkan nilai b!")
            return
        if not entry_fungsi.get().strip():
            messagebox.showerror("Error", "Masukkan fungsi f(x)!")
            return
        
        a = float(entry_a.get())
        b = float(entry_b.get())
        toleransi = float(entry_tol.get())
        max_iter = int(entry_max.get())
        fungsi_str = entry_fungsi.get()
        
        akar, pesan = regula_falsi(a, b, toleransi, max_iter, fungsi_str)
        
        text_hasil.config(state=tk.NORMAL)
        text_hasil.delete(1.0, tk.END)
        text_hasil.insert(tk.END, f"f(x) = {fungsi_str}\n")
        text_hasil.insert(tk.END, f"Interval: [{a}, {b}]\n")
        text_hasil.insert(tk.END, "-" * 30 + "\n")
        text_hasil.insert(tk.END, pesan)
        text_hasil.config(state=tk.DISABLED)
        
    except ValueError as e:
        messagebox.showerror("Error", str(e))
    except:
        messagebox.showerror("Error", "Input tidak valid!")

def reset():
    entry_a.delete(0, tk.END)
    entry_b.delete(0, tk.END)
    entry_tol.delete(0, tk.END)
    entry_max.delete(0, tk.END)
    entry_fungsi.delete(0, tk.END)
    entry_tol.insert(0, "0.0001")
    entry_max.insert(0, "100")
    text_hasil.config(state=tk.NORMAL)
    text_hasil.delete(1.0, tk.END)
    text_hasil.config(state=tk.DISABLED)

# GUI Setup
root = tk.Tk()
root.title("Metode Regula Falsi")
root.geometry("400x350")
root.resizable(False, False)

# Frame Input
frame_input = tk.LabelFrame(root, text="Input", padx=10, pady=10)
frame_input.pack(padx=10, pady=10, fill="x")

tk.Label(frame_input, text="f(x) =").grid(row=0, column=0, sticky="e", pady=5)
entry_fungsi = tk.Entry(frame_input, width=30)
entry_fungsi.grid(row=0, column=1, columnspan=3, pady=5)

tk.Label(frame_input, text="Contoh: x**3 - x - 2", font=("Arial", 8), fg="gray").grid(row=1, column=1, sticky="w")

tk.Label(frame_input, text="a =").grid(row=2, column=0, sticky="e", pady=5)
entry_a = tk.Entry(frame_input, width=12)
entry_a.grid(row=2, column=1, pady=5)

tk.Label(frame_input, text="b =").grid(row=2, column=2, sticky="e", pady=5)
entry_b = tk.Entry(frame_input, width=12)
entry_b.grid(row=2, column=3, pady=5)

tk.Label(frame_input, text="Toleransi =").grid(row=3, column=0, sticky="e", pady=5)
entry_tol = tk.Entry(frame_input, width=12)
entry_tol.grid(row=3, column=1, pady=5)
entry_tol.insert(0, "0.0001")

tk.Label(frame_input, text="Max Iter =").grid(row=3, column=2, sticky="e", pady=5)
entry_max = tk.Entry(frame_input, width=12)
entry_max.grid(row=3, column=3, pady=5)
entry_max.insert(0, "100")

# Tombol
frame_btn = tk.Frame(root)
frame_btn.pack(pady=10)

tk.Button(frame_btn, text="Hitung", command=hitung, width=12, bg="#4CAF50", fg="white").pack(side=tk.LEFT, padx=5)
tk.Button(frame_btn, text="Reset", command=reset, width=12, bg="#f44336", fg="white").pack(side=tk.LEFT, padx=5)

# Hasil
frame_hasil = tk.LabelFrame(root, text="Hasil", padx=10, pady=10)
frame_hasil.pack(padx=10, pady=10, fill="both", expand=True)

text_hasil = tk.Text(frame_hasil, height=6, state=tk.DISABLED)
text_hasil.pack(fill="both", expand=True)

root.mainloop()
