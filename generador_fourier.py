
import os
os.environ['LC_NUMERIC'] = 'C'
import tkinter as tk
from tkinter import ttk, filedialog
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

MAX_HARMONICS = 10
N_SAMPLES = 500

class FourierApp:
    def __init__(self, master):
        self.master = master
        master.title("Generador de Series de Fourier")
        master.geometry("1000x800")

        # --- Main Frames ---
        self.controls_frame = ttk.Frame(master, padding="10")
        self.controls_frame.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)
        self.plot_frame = ttk.Frame(master, padding="10")
        self.plot_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # --- Matplotlib Figure ---
        self.fig, self.ax = plt.subplots(figsize=(8, 6))
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.plot_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        # --- Control Widgets ---
        self.sliders = {"amp": [], "phase": []}
        self.create_controls()

        # --- Initial Plot ---
        self.update_plot()

    def create_controls(self):
        # --- General Controls ---
        general_frame = ttk.LabelFrame(self.controls_frame, text="Controles Generales", padding="10")
        general_frame.pack(fill=tk.X, pady=5)

        ttk.Label(general_frame, text="Nº de Armónicas:").pack(pady=(0, 5))
        self.n_harmonics_slider = tk.Scale(general_frame, from_=1, to=MAX_HARMONICS, resolution=2, orient=tk.HORIZONTAL, command=self.update_plot)
        self.n_harmonics_slider.set(5)
        self.n_harmonics_slider.pack(fill=tk.X)

        # --- Distortion Controls ---
        dist_frame = ttk.LabelFrame(self.controls_frame, text="Distorsión de Armónicas", padding="10")
        dist_frame.pack(fill=tk.X, pady=5)

        # Create tabs for Amplitude and Phase
        notebook = ttk.Notebook(dist_frame)
        amp_tab = ttk.Frame(notebook)
        phase_tab = ttk.Frame(notebook)
        notebook.add(amp_tab, text='Atenuación (Amplitud)')
        notebook.add(phase_tab, text='Retardo (Fase)')
        notebook.pack(expand=True, fill="both")

        for i in range(1, MAX_HARMONICS + 1, 2):
            # Amplitude Sliders
            amp_frame = ttk.Frame(amp_tab)
            amp_frame.pack(fill=tk.X, pady=2)
            ttk.Label(amp_frame, text=f"Armónica {i}:").pack(side=tk.LEFT)
            amp_slider = tk.Scale(amp_frame, from_=0, to=1, resolution=0.01, orient=tk.HORIZONTAL, command=self.update_plot, length=150)
            amp_slider.set(1.0)
            amp_slider.pack(side=tk.RIGHT)
            self.sliders["amp"].append(amp_slider)

            # Phase Sliders
            phase_frame = ttk.Frame(phase_tab)
            phase_frame.pack(fill=tk.X, pady=2)
            ttk.Label(phase_frame, text=f"Armónica {i}:").pack(side=tk.LEFT)
            phase_slider = tk.Scale(phase_frame, from_=-np.pi, to=np.pi, resolution=0.01, orient=tk.HORIZONTAL, command=self.update_plot, length=150)
            phase_slider.set(0)
            phase_slider.pack(side=tk.RIGHT)
            self.sliders["phase"].append(phase_slider)

        # --- Action Buttons ---
        action_frame = ttk.Frame(self.controls_frame, padding="10")
        action_frame.pack(fill=tk.X, pady=10)

        self.reset_button = ttk.Button(action_frame, text="Resetear a Señal Cuadrada", command=self.reset_signal)
        self.reset_button.pack(fill=tk.X, pady=5)

        self.save_button = ttk.Button(action_frame, text="Guardar Gráfico (Evidencia)", command=self.save_plot)
        self.save_button.pack(fill=tk.X, pady=5)

    def reset_signal(self):
        """ Resets all sliders to their default values to produce a perfect square wave. """
        for slider in self.sliders["amp"]:
            slider.set(1.0)
        for slider in self.sliders["phase"]:
            slider.set(0)
        # This will trigger the update_plot via the slider's command
        self.n_harmonics_slider.set(self.n_harmonics_slider.get())


    def update_plot(self, _=None):
        """ Main function to recalculate and redraw the signal. """
        n_harmonics_total = self.n_harmonics_slider.get()
        
        # Time vector for two periods
        t = np.linspace(0, 4 * np.pi, N_SAMPLES)
        y = np.zeros_like(t)

        # Get current slider values
        amplitudes = [s.get() for s in self.sliders["amp"]]
        phases = [s.get() for s in self.sliders["phase"]]

        # Fourier Series Calculation
        for i, n in enumerate(range(1, MAX_HARMONICS + 1, 2)):
            if n <= n_harmonics_total:
                amplitude_factor = amplitudes[i]
                phase_shift = phases[i]
                
                # Fourier series term for a square wave
                term = (4 / np.pi) * (1 / n) * np.sin(n * t + phase_shift)
                y += amplitude_factor * term

        # Plotting
        self.ax.clear()
        self.ax.plot(t, y, label=f"Suma de { (n_harmonics_total + 1) // 2 } armónicas")
        self.ax.set_title("Serie de Fourier de una Señal Periódica")
        self.ax.set_xlabel("Tiempo (t)")
        self.ax.set_ylabel("Amplitud")
        self.ax.grid(True)
        self.ax.legend()
        self.ax.set_ylim(-2, 2) # Set fixed y-axis limits
        
        # Set x-axis ticks to be in terms of pi
        self.ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda val, pos: f'{val/np.pi:.1f}π'))
        self.ax.xaxis.set_major_locator(plt.MultipleLocator(base=np.pi))

        self.canvas.draw()

    def save_plot(self):
        """ Saves the current plot to a file. """
        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("All files", "*.*")],
            title="Guardar gráfico como..."
        )
        if file_path:
            self.fig.savefig(file_path)
            print(f"Gráfico guardado en: {file_path}")


if __name__ == "__main__":
    root = tk.Tk()
    app = FourierApp(root)
    root.mainloop()
