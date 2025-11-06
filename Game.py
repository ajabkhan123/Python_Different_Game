import datetime
import time

end_time=datetime.datetime(2024,6,18)
site_block= ["www.nasa.gov","www.facebook.com"]
host_path= "C:/Windows/System32/drivers/etc/hosts"
redirect="127.0.0.1"

while True:
    if datetime.datetime.now()<end_time:
        print("satart blacking")
        with open(host_path,"r+") as host_file:
            content= host_file.readline()
            for website in  site_black:
                if website not in content:
                    host_file.write(redirect + " "+website+ "\n")
                else:
                    pass
    else:
        with open(host_path,"r+") as host_file:
            content =host_file.readline()
            host_file.seek(0)
            for lines in content :
                if not any(website in lines for website in site_black):
                    host_file.write(lines)

            host_file.truncate()

        time.sleep(5)