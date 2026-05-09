import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk
from pathlib import Path
from PIL import Image, ImageTk


BG_COLOR = "#0f172a"
CARD_COLOR = "#1e293b"
PRIMARY_COLOR = "#38bdf8"
PRIMARY_DARK = "#0284c7"
TEXT_COLOR = "#f8fafc"
MUTED_TEXT = "#94a3b8"
BORDER_COLOR = "#334155"
SUCCESS_COLOR = "#22c55e"


def baslat_arayuz(model):

    def gorsel_goster(dosya_yolu):
        image = Image.open(dosya_yolu).convert("RGB")
        image.thumbnail((360, 300))

        tk_image = ImageTk.PhotoImage(image)

        gorsel_label.config(image=tk_image, text="")
        gorsel_label.image = tk_image

        dosya_adi = Path(dosya_yolu).name
        secilen_dosya_label.config(text=f"Seçilen dosya: {dosya_adi}")

    def gorsel_yukle():
        dosya_yolu = filedialog.askopenfilename(
            title="Bir görsel seç",
            filetypes=[
                ("Görsel Dosyaları", "*.jpg *.jpeg *.png *.bmp *.webp")
            ]
        )

        if dosya_yolu == "":
            return

        try:
            gorsel_goster(dosya_yolu)

            predicted_class, confidence, probability_dict = model.predict(dosya_yolu)

            sonuc_degeri_label.config(
                text=predicted_class,
                fg=PRIMARY_COLOR
            )

            guven_degeri_label.config(
                text=f"%{confidence:.2f}",
                fg=SUCCESS_COLOR
            )

            probabilities_text = ""

            for class_name, probability in probability_dict.items():
                probabilities_text += f"{class_name:<10}: %{probability:.2f}\n"

            olasilik_text.config(state="normal")
            olasilik_text.delete("1.0", tk.END)
            olasilik_text.insert(tk.END, probabilities_text)
            olasilik_text.config(state="disabled")

        except Exception as error:
            messagebox.showerror("Tahmin Hatası", str(error))

    pencere = tk.Tk()
    pencere.title("Hava Durumu Sınıflandırma")
    pencere.geometry("950x620")
    pencere.resizable(False, False)
    pencere.configure(bg=BG_COLOR)

    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "Modern.TButton",
        font=("Segoe UI", 12, "bold"),
        padding=12,
        background=PRIMARY_COLOR,
        foreground=BG_COLOR,
        borderwidth=0
    )

    style.map(
        "Modern.TButton",
        background=[
            ("active", PRIMARY_DARK),
            ("pressed", PRIMARY_DARK)
        ],
        foreground=[
            ("active", TEXT_COLOR),
            ("pressed", TEXT_COLOR)
        ]
    )

    header_frame = tk.Frame(pencere, bg=BG_COLOR)
    header_frame.pack(fill="x", padx=30, pady=(25, 10))

    baslik_label = tk.Label(
        header_frame,
        text="Hava Durumu Görüntü Sınıflandırma",
        font=("Segoe UI", 24, "bold"),
        bg=BG_COLOR,
        fg=TEXT_COLOR
    )
    baslik_label.pack(anchor="w")

    aciklama_label = tk.Label(
        header_frame,
        text="Bir görsel yükleyin, model tahmin sonucunu ve sınıf olasılıklarını görüntüleyin.",
        font=("Segoe UI", 11),
        bg=BG_COLOR,
        fg=MUTED_TEXT
    )
    aciklama_label.pack(anchor="w", pady=(6, 0))

    ana_frame = tk.Frame(pencere, bg=BG_COLOR)
    ana_frame.pack(fill="both", expand=True, padx=30, pady=15)

    sol_kart = tk.Frame(
        ana_frame,
        bg=CARD_COLOR,
        highlightbackground=BORDER_COLOR,
        highlightthickness=1
    )
    sol_kart.pack(side="left", fill="both", expand=True, padx=(0, 12))

    sol_baslik = tk.Label(
        sol_kart,
        text="Görsel Yükleme",
        font=("Segoe UI", 17, "bold"),
        bg=CARD_COLOR,
        fg=TEXT_COLOR
    )
    sol_baslik.pack(anchor="w", padx=22, pady=(22, 5))

    sol_aciklama = tk.Label(
        sol_kart,
        text="Test etmek istediğiniz hava durumu görselini seçin.",
        font=("Segoe UI", 10),
        bg=CARD_COLOR,
        fg=MUTED_TEXT
    )
    sol_aciklama.pack(anchor="w", padx=22, pady=(0, 18))

    gorsel_yukle_button = ttk.Button(
        sol_kart,
        text="Görsel Yükle",
        style="Modern.TButton",
        command=gorsel_yukle
    )
    gorsel_yukle_button.pack(anchor="w", padx=22, pady=(0, 18))

    gorsel_panel = tk.Frame(
        sol_kart,
        bg=BG_COLOR,
        highlightbackground=BORDER_COLOR,
        highlightthickness=1,
        width=390,
        height=320
    )
    gorsel_panel.pack(padx=22, pady=10)
    gorsel_panel.pack_propagate(False)

    gorsel_label = tk.Label(
        gorsel_panel,
        text="Henüz görsel yüklenmedi",
        font=("Segoe UI", 12),
        bg=BG_COLOR,
        fg=MUTED_TEXT
    )
    gorsel_label.pack(expand=True)

    secilen_dosya_label = tk.Label(
        sol_kart,
        text="Seçilen dosya: -",
        font=("Segoe UI", 9),
        bg=CARD_COLOR,
        fg=MUTED_TEXT
    )
    secilen_dosya_label.pack(anchor="w", padx=22, pady=(8, 0))

    sag_kart = tk.Frame(
        ana_frame,
        bg=CARD_COLOR,
        highlightbackground=BORDER_COLOR,
        highlightthickness=1
    )
    sag_kart.pack(side="right", fill="both", expand=True, padx=(12, 0))

    sag_baslik = tk.Label(
        sag_kart,
        text="Model Sonuçları",
        font=("Segoe UI", 17, "bold"),
        bg=CARD_COLOR,
        fg=TEXT_COLOR
    )
    sag_baslik.pack(anchor="w", padx=22, pady=(22, 5))

    sag_aciklama = tk.Label(
        sag_kart,
        text="Tahmin edilen sınıf ve olasılık değerleri burada görüntülenir.",
        font=("Segoe UI", 10),
        bg=CARD_COLOR,
        fg=MUTED_TEXT
    )
    sag_aciklama.pack(anchor="w", padx=22, pady=(0, 18))

    sonuc_kutu = tk.Frame(
        sag_kart,
        bg=BG_COLOR,
        highlightbackground=BORDER_COLOR,
        highlightthickness=1
    )
    sonuc_kutu.pack(fill="x", padx=22, pady=(0, 15))

    sonuc_baslik_label = tk.Label(
        sonuc_kutu,
        text="Tahmin Edilen Sınıf",
        font=("Segoe UI", 10),
        bg=BG_COLOR,
        fg=MUTED_TEXT
    )
    sonuc_baslik_label.pack(anchor="w", padx=16, pady=(14, 2))

    sonuc_degeri_label = tk.Label(
        sonuc_kutu,
        text="-",
        font=("Segoe UI", 20, "bold"),
        bg=BG_COLOR,
        fg=PRIMARY_COLOR
    )
    sonuc_degeri_label.pack(anchor="w", padx=16, pady=(0, 14))

    guven_kutu = tk.Frame(
        sag_kart,
        bg=BG_COLOR,
        highlightbackground=BORDER_COLOR,
        highlightthickness=1
    )
    guven_kutu.pack(fill="x", padx=22, pady=(0, 15))

    guven_baslik_label = tk.Label(
        guven_kutu,
        text="Güven Oranı",
        font=("Segoe UI", 10),
        bg=BG_COLOR,
        fg=MUTED_TEXT
    )
    guven_baslik_label.pack(anchor="w", padx=16, pady=(14, 2))

    guven_degeri_label = tk.Label(
        guven_kutu,
        text="-",
        font=("Segoe UI", 20, "bold"),
        bg=BG_COLOR,
        fg=SUCCESS_COLOR
    )
    guven_degeri_label.pack(anchor="w", padx=16, pady=(0, 14))

    olasilik_baslik = tk.Label(
        sag_kart,
        text="Sınıf Olasılıkları",
        font=("Segoe UI", 13, "bold"),
        bg=CARD_COLOR,
        fg=TEXT_COLOR
    )
    olasilik_baslik.pack(anchor="w", padx=22, pady=(5, 8))

    olasilik_text = tk.Text(
        sag_kart,
        width=40,
        height=10,
        font=("Consolas", 11),
        bg=BG_COLOR,
        fg=TEXT_COLOR,
        insertbackground=TEXT_COLOR,
        relief="flat",
        padx=12,
        pady=10
    )
    olasilik_text.pack(fill="both", expand=True, padx=22, pady=(0, 20))
    olasilik_text.insert(tk.END, "Henüz tahmin yapılmadı.")
    olasilik_text.config(state="disabled")

    footer_label = tk.Label(
        pencere,
        text="Model: model/best_weather_cnn.pth",
        font=("Segoe UI", 9),
        bg=BG_COLOR,
        fg=MUTED_TEXT
    )
    footer_label.pack(pady=(0, 15))

    pencere.mainloop()