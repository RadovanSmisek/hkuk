from signal_plot_ops import load_signal_from_txt, signal_avg, plot_signal

def main():
    file_path = "ekg_signal.txt"

    print("--- Spouštím hlavní skript use_signal_plot_ops.py ---")

    try:
        # Volání importovaných funkcí
        signal_data = load_signal_from_txt(file_path)
        avg_val = signal_avg(signal_data)

        print(f"Signál načten. Průměrná hodnota: {avg_val:.4f}")

        # Vykreslení
        plot_signal(signal_data)

    except FileNotFoundError:
        print("Chyba: Ujisti se, že 'ekg_signal.txt' je ve stejné složce.")


if __name__ == "__main__":
    main()