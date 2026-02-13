import matplotlib.pyplot as plt
import numpy as np
import os

def lade_daten(dateipfad):
    daten = np.genfromtxt(
        dateipfad,
        delimiter=',',
        skip_header=1,
        dtype=str,
        autostrip=True
    )

    namen = daten[:, 0]
    werte_roh = daten[:, 1]

    werte = np.array([
        float(w) if w.strip() != "" else np.nan
        for w in werte_roh
    ])

    return dict(zip(namen, werte))



dict25  = lade_daten('/local/work/joe_beine/WIN-KID/Evaluation25/Per_Organism_Evaluation_accuracy.csv')
dict50  = lade_daten('/local/work/joe_beine/WIN-KID/Evaluation50/Per_Organism_Evaluation_accuracy.csv')
dict75  = lade_daten('/local/work/joe_beine/WIN-KID/Evaluation75/Per_Organism_Evaluation_accuracy.csv')
dict100 = lade_daten('/local/work/joe_beine/WIN-KID/Evaluation100/Per_Organism_Evaluation_accuracy.csv')


gemeinsame_keys = sorted(set(dict25) & set(dict50) & set(dict75) & set(dict100))

x = [25, 50, 75, 100]


output_dir = '/local/work/joe_beine/WIN-KID/Evaluation25/Plots_je_10'
os.makedirs(output_dir, exist_ok=True)


batch_size = 10
for batch_start in range(0, len(gemeinsame_keys), batch_size):
    batch_keys = gemeinsame_keys[batch_start: batch_start + batch_size]

    fig, ax = plt.subplots(figsize=(10, 6))

    for key in batch_keys:
        y = [
            dict25.get(key, np.nan),
            dict50.get(key, np.nan),
            dict75.get(key, np.nan),
            dict100.get(key, np.nan)
        ]

        
        if not all(np.isnan(v) for v in y):
            ax.plot(x, y, marker='o', label=key)

    ax.set_xlabel('ECO')
    ax.set_ylabel('Accuracy')
    ax.set_xticks(x)
    ax.grid(True)
    ax.set_title(f'Accuracy Vergleich (Strings {batch_start+1} bis {batch_start+len(batch_keys)})')
    ax.legend(ncol=2, fontsize=8)
    fig.tight_layout()

    
    fig.savefig(f"{output_dir}/accuracy_plot_{batch_start+1}_bis_{batch_start+len(batch_keys)}.png")
    plt.close(fig)







      
