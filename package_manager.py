from storage import*
import random
def get_packages():
    packages=load_packages()
    return packages
def search_packages(question):
    packages=get_packages()
    results=[]
    question=question.strip().lower()
    for i in packages:
        first_name=i["first_name"].lower()
        last_name=i["last_name"].lower()
        tracking=str(i["tracking_code"]).lower()
        if (question in first_name or question in last_name or question in tracking or question in first_name+" "+last_name):
            results.append(i)
    return results
def register_package(first_name,last_name,tracking,carrier,status):
    packages=get_packages()
    if tracking_exists(tracking):
        return False
    new={"id":generate_id(),"first_name":first_name,"last_name":last_name,"tracking_code":tracking,"carrier":carrier,"status":status}
    packages.append(new)
    save_packages(packages)
    return True
def remove_package(tracking_code):
    print("Received tracking code:", repr(tracking_code))
    packages = get_packages()
    print("Packages before deletion:", packages)
    updated_packages = []
    for i in packages:
        print("Checking:", repr(i["tracking_code"]))
        if str(i["tracking_code"]).strip() != str(tracking_code).strip():
            updated_packages.append(i)
    save_packages(updated_packages)
    print("Packages after deletion:", get_packages())
def tracking_exists(tracking_code):
    packages=get_packages()
    for i in packages:
        if i["tracking_code"]==tracking_code:
            return True
    return False
def generate_id():
    packages=get_packages()
    packages_id=random.randint(100000,999999)
    for i in packages:
        if i["id"]==packages_id:
            return generate_id()
    return packages_id
def update_package_status(tracking_code,new_status):
    packages=get_packages()
    for i in packages:
        if str(i["tracking_code"])==str(tracking_code):
            i["status"]=new_status
            save_packages(packages)
            return True
    return False