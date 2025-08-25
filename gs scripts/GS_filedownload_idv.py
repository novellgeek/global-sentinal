import requests
import os
import zipfile
import tempfile

# Credentials
USERNAME = 'NZL_SpOC@globalsentinel.net'
PASSWORD = 'Password1234!!!!'

FOLDER_IDS = ['23718', '23712', '23725']
RECURSIVE = 'true'

LOGIN_URL = 'https://www.globalsentinel.net/ajaxauth/login'
BASE_DOWNLOAD_URL = 'https://www.globalsentinel.net/fileshare/query/class/download/FOLDER_ID/{}/recursive/{}'

AGGREGATE_ROOT = 'aggregated_data'

def login_to_globalsentinel(session):
    session.headers.update({'User-Agent': 'GlobalSentinelDownloader/1.0'})
    response = session.post(LOGIN_URL, data={'identity': USERNAME, 'password': PASSWORD})
    if response.status_code != 200:
        raise Exception(f"Login failed: {response.text}")

def download_and_append_with_structure(session, folder_id):
    download_url = BASE_DOWNLOAD_URL.format(folder_id, RECURSIVE)
    zip_filename = f'temp_{folder_id}.zip'

    print(f"📥 Downloading Folder ID: {folder_id}")
    response = session.get(download_url, stream=True)

    if response.status_code == 200 and int(response.headers.get('content-length', 0)) > 0:
        with open(zip_filename, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        print(f"✅ Download complete: {zip_filename}")

        with tempfile.TemporaryDirectory() as temp_dir:
            with zipfile.ZipFile(zip_filename, 'r') as zip_ref:
                zip_ref.extractall(temp_dir)
            print(f"📂 Extracted ZIP to temporary folder")

            # Traverse extracted files
            for root, _, files in os.walk(temp_dir):
                for file in files:
                    full_path = os.path.join(root, file)
                    rel_path = os.path.relpath(full_path, start=temp_dir)
                    dest_path = os.path.join(AGGREGATE_ROOT, rel_path)

                    os.makedirs(os.path.dirname(dest_path), exist_ok=True)

                    # Read new lines
                    with open(full_path, 'r', encoding='utf-8', errors='ignore') as src_file:
                        new_lines = src_file.readlines()

                    # Read existing lines if file exists
                    existing_lines = set()
                    if os.path.exists(dest_path):
                        with open(dest_path, 'r', encoding='utf-8', errors='ignore') as dest_file:
                            existing_lines = set(dest_file.readlines())

                    to_append = [line for line in new_lines if line not in existing_lines]

                    if to_append:
                        with open(dest_path, 'a', encoding='utf-8') as dest_file:
                            dest_file.writelines(to_append)
                        print(f"➕ Appended {len(to_append)} lines to: {rel_path}")
                    else:
                        print(f"🔁 No new lines to append for: {rel_path}")

        os.remove(zip_filename)

    else:
        print(f"❌ Failed to download folder {folder_id}: {response.text}\n")

def main():
    with requests.Session() as session:
        try:
            login_to_globalsentinel(session)
            for folder_id in FOLDER_IDS:
                download_and_append_with_structure(session, folder_id)
        except Exception as e:
            print("❗ Error:", e)

if __name__ == "__main__":
    main()
