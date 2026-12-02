import urllib.request
import json

url = "https://open-meteo.com"
data = json.loads(urllib.request.urlopen(url).read().decode())

noida_pm25_live = data["current"]["pm2_5"]
who_safe_limit = 15.0
csir_pm_reduction = 0.315

post_agnihotra_pm25 = round(noida_pm25_live * (1 - csir_pm_reduction), 2)
danger_multiplier = round(noida_pm25_live / who_safe_limit, 1)

print(f"Noida Live PM2.5: {noida_pm25_live} ug/m3 ({danger_multiplier}x above WHO safe limit)")
print(f"Post-Agnihotra Indoor PM2.5 (31.5% drop): {post_agnihotra_pm25} ug/m3\n")

for label, val in [
    ("WHO Safe Limit", who_safe_limit),
    ("Post-Agnihotra", post_agnihotra_pm25),
    ("Noida Live Smog", noida_pm25_live),
]:
    bars = "#" * int(val / 10)
    print(f"{label:16} | {bars} ({val} ug/m3)")
