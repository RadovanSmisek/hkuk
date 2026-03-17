import matplotlib.pyplot as plt

import matplotlib.pyplot as plt


def load_signal_from_txt(path):
    """Načte hodnoty ze souboru .txt (jedna hodnota na řádek)."""
    values = []
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            if line.strip():
                values.append(float(line.strip()))
    return values


def signal_min(values):
    return min(values)


def signal_max(values):
    return max(values)


def signal_avg(values):
    return sum(values) / len(values) if values else 0


def plot_signal(values):
    """Vykreslí čárový graf signálu."""
    plt.figure(figsize=(10, 4))
    plt.plot(values, color='red', linewidth=0.8)
    plt.title("Průběh signálu EKG")
    plt.xlabel("Vzorek [-]")
    plt.ylabel("Amplituda")
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.show()


# --- DEMONSTRACE (Mimo blok - NEVHODNÉ PŘI IMPORTU) ---
# print("!!! Tento řádek se vypíše VŽDY, i když modul jen importuješ !!!")

if __name__ == "__main__":
    print("--- Spouštím testovací blok modulu signal_plot_ops.py ---")

    path = "ekg_signal.txt"
    try:
        data = load_signal_from_txt(path)
        print(f"Minimum: {signal_min(data)}")
        print(f"Maximum: {signal_max(data)}")
        print(f"Průměr:  {signal_avg(data):.4f}")

        plot_signal(data)
    except FileNotFoundError:
        print(f"Chyba: Soubor '{path}' nebyl nalezen ve složce.")