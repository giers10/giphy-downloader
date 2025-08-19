import requests
from bs4 import BeautifulSoup
import os
import re

# Read URLs from links.txt (one per line, skipping empty lines)
with open("links.txt", "r", encoding="utf-8") as f:
    giphy_urls = [line.strip() for line in f if line.strip()]

save_dir = "downloaded_gifs"
os.makedirs(save_dir, exist_ok=True)

for url in giphy_urls:
    print(f"Processing {url}")
    try:
        resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(resp.text, "html.parser")
        gif_img = soup.find("img", class_="giphy-gif-img")
        if not gif_img:
            print("  Could not find gif image.")
            continue
        gif_url = gif_img["src"]

        # Use the unique ID from the GIF URL as the filename
        m = re.search(r'/([A-Za-z0-9]+)(?:/giphy\.gif)?$', gif_url)
        if m:
            unique_id = m.group(1)
        else:
            unique_id = gif_url.split("/")[-2]  # fallback

        out_path = os.path.join(save_dir, f"{unique_id}.gif")
        with requests.get(gif_url, stream=True) as gif_resp:
            gif_resp.raise_for_status()
            with open(out_path, "wb") as f:
                for chunk in gif_resp.iter_content(chunk_size=8192):
                    f.write(chunk)
        print(f"  Saved to {out_path}")
    except Exception as e:
        print(f"  Failed to download {url}: {e}")