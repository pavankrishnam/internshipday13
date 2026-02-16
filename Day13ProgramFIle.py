# To create, write, read CSV file and create another CSV using dictionary
import csv
with open("employee_data.csv","w",newline="") as file:
    writer=csv.writer(file)
    writer.writerow(["Name","Age","Department"])
    writer.writerow(["Adil","25","HR"])
    writer.writerow(["Krishna","30","Finance"])
    writer.writerow(["Raam","28","IT"])
print("Employee Data Written Successfully")
print("\nReading employee_data.csv...")
with open("employee_data.csv","r") as file:
    reader=csv.reader(file)
    for row in reader:
        print(row)
with open("employee_dict.csv","w",newline="") as file:
    fieldnames=["Name","Age","Department"]
    writer=csv.DictWriter(file,fieldnames=fieldnames)
    writer.writeheader()
    writer.writerow({"Name":"Suresh","Age":"36","Department":"Accounting"})
    writer.writerow({"Name":"Maneesh","Age":"53","Department":"Marketing"})
print("\nDictionary CSV file created")



# To display current date, time and formatted date
import datetime
now=datetime.datetime.now()
print("System Date Is:",now.date())
print("System Time Is:",now.time())
print("\nYear Is:",now.year)
print("Month Is:",now.month)
print("Day Is:",now.day)
print("\nFormatted Date and Time Is:",now.strftime("%Y-%m-%d %H:%M:%S"))



# To display the timestamp,readable time & wait for 2 seconds
import time
print("The Current Timestamp Is:",time.time())
print("The Readable Time Is:",time.ctime())
print("\nWaiting for 2 seconds")
time.sleep(2)
print("Continuing execution")



# To create zip and tar backup & show the files inside
import zipfile,tarfile
print("Creating backup.zip")  # ZIP Backup
with zipfile.ZipFile("backup.zip","w") as zipf:
    zipf.write("employee_data.csv")
    zipf.write("employee_dict.csv")
with zipfile.ZipFile("backup.zip","r") as zipf:
    print("\nFiles inside backup.zip:")
    print(zipf.namelist())
print("\nCreating backup.tar.gz")    # TAR Backup
with tarfile.open("backup.tar.gz","w:gz") as tar:
    tar.add("employee_data.csv")
    tar.add("employee_dict.csv")
with tarfile.open("backup.tar.gz","r:gz") as tar:
    print("\nFiles inside backup.tar.gz:")
    print(tar.getnames())
print("\nBackup process is now completed successfully")



# To run backup in background using threading
import threading,time
def backup():
    for i in range(3):
        print("Backup is running in the background")
        time.sleep(2)
t1=threading.Thread(target=backup)
t1.start()
print("\nMain program continues working")
t1.join()
print("\nMain thread is finished")
print("The program is completed successfully")


