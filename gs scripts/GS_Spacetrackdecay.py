import requests

def main():
    try:
        base_url = "https://www.globalsentinel.net"
        auth_path = "/ajaxauth/login"
        user_name = "nzl_spoc@globalsentinel.net"
        password = "Password1234!!!!"  #this will need to be changed on the day
        decay_epoch = input("Enter the DECAY_EPOCH (format: YYYY-MM-DD--YYYY-MM-DD): ")
        query = f"/basicspacedata/query/class/decay/DECAY_EPOCH/{decay_epoch}/orderby/NORAD_CAT_ID,PRECEDENCE/format/csv"

        session = requests.Session()
        auth_response = session.post(base_url + auth_path, data={"identity": user_name, "password": password})

        # Check if authentication was successful
        if auth_response.status_code != 200:
            raise Exception(f"Authentication failed: {auth_response.status_code} - {auth_response.text}")

        response = session.get(base_url + query)

        # Debugging: Print the actual response headers and text
        #print("Response Headers:", response.headers)
        #print("Response Text:", response.text[:500])  # Print only the first 500 characters for brevity

        # Check if the response is in CSV format
        if "application/csv" in response.headers.get('Content-Type', ''):
            # Specify the CSV file name
            csv_file = "C:\\Users\\HP\\Desktop\\GS\\GS_Files\\Output\\spacetrack_DECAY.csv"

            # Write the response content directly to the CSV file
            with open(csv_file, mode='w', newline='') as file:
                file.write(response.text)
            print(f"Data successfully saved to {csv_file}")
        else:
            raise ValueError("Response is not in CSV format")

        session.get(base_url + "/ajaxauth/logout")

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()