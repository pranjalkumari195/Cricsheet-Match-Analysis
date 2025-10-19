import os
import requests

# ---------- Settings ----------
# Folder to save JSON files
save_folder = "cricsheet_json"
os.makedirs(save_folder, exist_ok=True)

# Base GitHub API URL for CricSheet repo
api_base = "https://api.github.com/repos/cricsheet/cricsheet-data/contents/"

# Formats to download
formats = ["ODI", "T20", "Test", "IPL"]

# ---------- Function to get JSON file URLs from GitHub API ----------
def get_json_urls(format_name):
    url = api_base + format_name
    try:
        response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
        if response.status_code != 200:
            print(f"Failed to fetch {format_name}: Status {response.status_code}")
            return []
        data = response.json()
        # Only get files ending with .json
        json_files = [file['download_url'] for file in data if file['name'].endswith(".json")]
        return json_files
    except Exception as e:
        print(f"Error fetching {format_name}: {e}")
        return []
# ---------- Download function ----------
def download_file(url, folder):
    file_name = os.path.join(folder, url.split("/")[-1])
    try:
        response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
        if response.status_code == 200:
            with open(file_name, "wb") as f:
                f.write(response.content)
            print(f"Downloaded: {file_name}")
        else:
            print(f"Failed to download {url}: Status {response.status_code}")
    except Exception as e:
        print(f"Error downloading {url}: {e}")

# ---------- Main ----------
all_files = []
for fmt in formats:
    print(f"\nFetching {fmt} JSON files...")
    urls = get_json_urls(fmt)
    print(f"Found {len(urls)} {fmt} files.")
    all_files.extend(urls)

# ---------- Download all files ----------
print(f"\nTotal files to download: {len(all_files)}")
for idx, url in enumerate(all_files, start=1):
    download_file(url, save_folder)

print("\n✅ Download Complete! All files saved to 'cricsheet_json/' folder.")
