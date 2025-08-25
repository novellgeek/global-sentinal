import requests

def main():
    try:
        base_url = "https://www.globalsentinel.net"
        auth_path = "/ajaxauth/login"
        user_name = "nzl_spoc@globalsentinel.net"
        password = "Password1234!!!!"  # this will need to be changed on the day

        query = "/basicspacedata/query/class/gp/orderby/NORAD_CAT_ID/format/tle"

        session = requests.Session()
        session.post(base_url + auth_path, data={"identity": user_name, "password": password})

        response = session.get(base_url + query)

        with open("C:\\Users\\HP\\Desktop\\GS\\GS_Files\\Output\\GSspacetrack_TLE_Complete.tce", "a") as file:
            file.write(response.text)

        session.get(base_url + "/ajaxauth/logout")

    except Exception as e:
        print(e)

if __name__ == "__main__":
    main()
