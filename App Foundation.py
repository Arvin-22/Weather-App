import customtkinter as ctk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import requests as r
import datetime as d

# Fetch API Data
weather_api = (
    'https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&hourly=temperature_2m,relative_'
    'humidity_2m,precipitation&models=dwd_icon_seamless&timezone=auto&forecast_days=7'
)

data = r.get(weather_api).json()
raw_times = data['hourly']['time']  # Full ISO timestamps (e.g., '2026-07-31T00:00')
weather_temps = data['hourly']['temperature_2m']  # Y-axis values

highest_temp_one=0
for i in range(24):
    if int(data['hourly']['temperature_2m'][i]) > int(highest_temp_one):
        highest_temp_one=data['hourly']['temperature_2m'][i]

min_temp_one=100
for i in range(24):
    if int(data['hourly']['temperature_2m'][i]) < int(min_temp_one):
        min_temp_one=data['hourly']['temperature_2m'][i]

# Build X-Coordinates & Custom Display Labels
x_coords = list(range(len(raw_times)))  # Integer positions [0, 1, ..., 167]
weather_dates = []

for full_time in raw_times:
    date_part, time_part = full_time.split('T')
    hour = time_part.split(':')[0]

    # On midnight ('00'), display the Date ('07.31')
    if hour == '00':
        month, day = date_part.split('-')[1:3]
        weather_dates.append(f"{month}.{day}")
    # Otherwise, display just the hour ('01', '02', etc.)
    else:
        weather_dates.append(hour)




# GUI Setup
app = ctk.CTk()
app.title('Weather Forecast')
app.geometry('1980x1080')
app.update()
app.state("zoomed")

mainframe = ctk.CTkFrame(app, fg_color='azure', border_color='skyblue', border_width=20)
mainframe.pack(fill="both", expand=True, padx=10, pady=10)

summary_frame = ctk.CTkFrame(mainframe, width=400,border_color='azure',border_width=5,fg_color='lightcyan')
summary_frame.pack(side="left", fill="y", padx=20, pady=20)
summary_frame.pack_propagate(False)

filler1=ctk.CTkLabel(summary_frame,text='')
filler1.grid(row=0,column=0,padx=10,pady=20,rowspan=2)
date1=ctk.CTkLabel(summary_frame,text=f'{d.datetime.now().strftime('%b/%d')}',text_color='deepskyblue',
                   font=ctk.CTkFont(family="Arial", size=18, weight="bold"))
date1.grid(row=0,column=3,padx=10,pady=20)
date2=ctk.CTkLabel(summary_frame,text=f'{d.datetime.now().strftime('%A')}',text_color='deepskyblue',
                   font=ctk.CTkFont(family="Arial", size=18, weight="bold"))
date2.grid(row=0,column=1,padx=10,pady=20)
filler2=ctk.CTkLabel(summary_frame,text='')
filler2.grid(row=0,column=4,padx=10,pady=20,rowspan=2)

max_temp=ctk.CTkLabel(summary_frame,text=f'Max: {highest_temp_one}   Min: {min_temp_one}',text_color='deepskyblue',
                   font=ctk.CTkFont(family="Arial", size=18, weight="bold"))
max_temp.grid(row=1,column=2,pady=20)
chart_frame = ctk.CTkScrollableFrame(mainframe, orientation="horizontal")
chart_frame.pack(side="right", fill="both", expand=True, padx=(0, 20), pady=20)

fig = Figure(figsize=(65, 4), dpi=100)
ax = fig.add_subplot(111)

# Plot using NUMERICAL X-coordinates (x_coords) so points don't stack up!
ax.plot(x_coords, weather_temps, color='#1f77b4', linewidth=2, marker='o', markersize=3)
ax.fill_between(x_coords, weather_temps, color='#1f77b4', alpha=0.15)

# --- KEY FIX: Map custom labels ('07.31', '01', '02'...) onto the numerical ticks ---
ax.set_xticks(x_coords)
ax.set_xticklabels(weather_dates, fontsize=8)

# Chart styling
ax.grid(True, linestyle='--', alpha=0.5, color='gray')
ax.set_ylabel("Temperature (°C)", fontsize=10)
ax.set_title("7-Day Hourly Temperature Forecast", fontsize=12, pad=10)

fig.subplots_adjust(left=0.02, right=0.99, top=0.88, bottom=0.15)
ax.set_xmargin(0.005)

# Embed Chart in CTk Canvas
chart = FigureCanvasTkAgg(fig, master=chart_frame)
chart.draw()

canvas_widget = chart.get_tk_widget()
canvas_widget.pack(side="left", fill="y", anchor="w")

app.mainloop()