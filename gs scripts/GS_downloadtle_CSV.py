import requests
import csv

def main():
    try:
        base_url = "https://www.globalsentinel.net"
        auth_path = "/ajaxauth/login"
        user_name = "nzl_spoc@globalsentinel.net"
        password = "Password1234!!!!"  # This will need to be changed on the day
        norad_cat_ids = read_norad_cat_ids_from_column_b("C:\\Users\\HP\\Desktop\\GS\\GS_Files\\gsspacetrack.csv")
        query = f"/basicspacedata/query/class/gp/NORAD_CAT_ID/{norad_cat_ids}/orderby/NORAD_CAT_ID/format/3le"

        session = requests.Session()
        auth_response = session.post(base_url + auth_path, data={"identity": user_name, "password": password})

        # Check if authentication was successful
        if auth_response.status_code != 200:
            raise Exception(f"Authentication failed: {auth_response.status_code} - {auth_response.text}")

        print("Authentication successful")

        # Debug: Print the query URL
        print("Query URL:", base_url + query)

        response = session.get(base_url + query)

        # Check if the response is successful
        if response.status_code != 200:
            raise Exception(f"Data retrieval failed: {response.status_code} - {response.text}")

        print("Data retrieval successful")

        with open("C:\\Users\\HP\\Desktop\\GS\\GS_Files\\Output\\spacetrackcsv_TLE.txt", "w") as file:
            file.write(response.text)

        print("Data successfully saved to spacetrackcsv_TLE.txt")

        session.get(base_url + "/ajaxauth/logout")

    except Exception as e:
        print("Error:", e)

def read_norad_cat_ids_from_column_b(file_path):
    norad_cat_ids = []
    with open(file_path, newline='') as csvfile:
        reader = csv.reader(csvfile)
        next(reader)  # Skip the header
        for row in reader:
            if len(row) > 1:
                norad_cat_ids.append(row[1].strip())
    return ",".join(norad_cat_ids)

if __name__ == "__main__":
    main()