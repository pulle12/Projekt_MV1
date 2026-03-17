import pandas as pd
import matplotlib.pyplot as plt
import ctypes
from PIL import Image
import os
import time
import sys

EXCEL_PATH = r'data.xlsx'
SHEET_NAME = '2025_WM_Py_exp'
BASE_IMAGE_PATH = r'mv1_55.png'
OUTPUT_IMAGE_PATH = r'mv1_live.png'

CHART_POS_X = 5
CHART_POS_Y = 640
CHART_SIZE = (820, 450)

def update_wallpaper():
    print("Lese Excel Daten...", end="")
    try:
        df = pd.read_excel(EXCEL_PATH, sheet_name=SHEET_NAME)
        df['Gap'] = pd.to_numeric(df['Gap'], errors='coerce')
        df = df.dropna(subset=['Gap'])

        if df.empty:
            print(" [FEHLER] Keine Daten gefunden.")
            return

        plt.figure(figsize=(6, 3.5), dpi=120) 
        plt.style.use('dark_background') 
        plt.plot(df['GP'], df['Gap'], color='#3671C6', linestyle='--', linewidth=2, alpha=0.6, label='Simulation')
        df_real = df[df['Type'] == 'Real']
        plt.plot(df_real['GP'], df_real['Gap'], color='#3671C6', linewidth=4, marker='o', markersize=6, label='Real')
        plt.axhline(y=0, color='#FF0040', linestyle='-', linewidth=1.5, alpha=0.9)

        if 'Leader' in df.columns:
            last_leader = None
            
            for i in range(len(df)):
                leader_name = str(df['Leader'].iloc[i])
                
                if leader_name.lower() != 'nan' and leader_name.lower() != 'none':
                    
                    if leader_name != last_leader or i == len(df) - 1:

                        plt.text(i, 3, leader_name.upper(), 
                                 color='#FF0040',
                                 fontsize=7,
                                 fontweight='bold', 
                                 ha='left',
                                 va='bottom')
                        
                        last_leader = leader_name
        
        current_gap = df['Gap'].iloc[-1]
        title_color = '#00FF00' if current_gap >= 0 else '#FF4444'
        prefix = "+" if current_gap > 0 else ""
        
        plt.title(f"GAP TO LEADER: {prefix}{int(current_gap)} PTS", color=title_color, fontweight='bold', fontsize=14)
        
        plt.xticks(range(len(df)), df['GP'], rotation=90, fontsize=7, color='#AAAAAA')
        plt.yticks(fontsize=10)
        
        plt.grid(True, alpha=0.15, linestyle='--')
        plt.gca().patch.set_alpha(0.0)
        plt.box(False)
        
        plt.tight_layout()
        plt.savefig('temp_chart.png', transparent=True)
        plt.close()

        base_img = Image.open(BASE_IMAGE_PATH).convert("RGBA")
        chart_img = Image.open('temp_chart.png').convert("RGBA")
        
        chart_img = chart_img.resize(CHART_SIZE, Image.Resampling.LANCZOS)

        base_img.paste(chart_img, (CHART_POS_X, CHART_POS_Y), chart_img)
        
        base_img.save(OUTPUT_IMAGE_PATH, format="PNG")
        print(" Bild generiert.", end="")

        abs_path = os.path.abspath(OUTPUT_IMAGE_PATH)
        ctypes.windll.user32.SystemParametersInfoW(20, 0, abs_path, 3)
        print(" Wallpaper aktualisiert!")

    except Exception as e:
        print(f"\n[FEHLER] {e}")

if __name__ == "__main__":
    print("--- MAX VERSTAPPEN WALLPAPER ENGINE GESTARTET ---")
    print(f"Überwache: {EXCEL_PATH}")
    
    last_mtime = 0
    
    while True:
        try:
            current_mtime = os.path.getmtime(EXCEL_PATH)
            
            if current_mtime != last_mtime:
                time.sleep(1) 
                update_wallpaper()
                last_mtime = current_mtime
            
            time.sleep(5) 
            
        except KeyboardInterrupt:
            sys.exit()
        except FileNotFoundError:
            print("Excel Datei nicht gefunden! Warte...")
            time.sleep(10)