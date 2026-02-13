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


gemeinsame_keys = set(dict25) & set(dict50) & set(dict75) & set(dict100)

x = [25, 50, 75, 100]


output_dir = '/local/work/joe_beine/WIN-KID/Evaluation25/Einzelplots'
os.makedirs(output_dir, exist_ok=True)

for key in sorted(gemeinsame_keys):

    y = [
        dict25.get(key, np.nan),
        dict50.get(key, np.nan),
        dict75.get(key, np.nan),
        dict100.get(key, np.nan)
    ]

  
    if all(np.isnan(v) for v in y):
        continue

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(x, y, marker='o')
    ax.set_xlabel('ECO')
    ax.set_ylabel('Accuracy')
    ax.set_xticks(x)
    ax.set_ylim(0, 1)        
    ax.grid(True)
    ax.set_title(f'Accuracy Verlauf für {key}')

    fig.tight_layout()

   
    safe_key = key.replace("/", "_").replace(" ", "_")
    
    plt.show()
    plt.savefig('/local/work/joe_beine/WIN-KID/Evaluation25/accuracy_plot.png')


    plt.close(fig)  






      
