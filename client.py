import requests
base="http://127.0.0.1:5000"
def get_all_packages():
    try:
        respond=requests.get(url=f"{base}/packages")
        if respond.status_code==200:
            return respond.json()
        return []
    except requests.exceptions.RequestException:
        return []
def create_package(first_name,last_name,tracking,carrier,status):
    data={"first_name":first_name,"last_name":last_name,"tracking_code":tracking,"carrier":carrier,"status":status}
    try:
        respond=requests.post(url=f"{base}/packages",json=data)
        return respond.status_code,respond.json()
    except requests.exceptions.RequestException:
        return None,{"message":"Connection Error"}
def update_package(tracking,new):
    data={"status":new}
    try:
        respond=requests.put(url=f"{base}/packages/{tracking}",json=data)
        return respond.status_code,respond.json()
    except requests.exceptions.RequestException:
        return None,{"message":"Connection Error"}
def delete_package(tracking):
    try:
        respond=requests.delete(url=f"{base}/packages/{tracking}")
        return respond.status_code,respond.json()
    except requests.exceptions.RequestException:
        return None,{"message":"Connection Error"}
def get_packages():
    return get_all_packages()
def register_package(first_name,last_name,tracking,carier,status):
    sc,result=create_package(first_name,last_name,tracking,carier,status)
    return sc==201
def remove_package(tracking):
    sc,result=delete_package(tracking)
    return sc==200
def update_package_status(tracking,new):
    sc,result=update_package(tracking,new)
    return sc==200
def search_packages(question):
    packages=get_packages()
    results=[]
    question=question.strip().lower()
    if not question:
        return results
    for i in packages:
        first_name=i["first_name"].lower()
        last_name=i["last_name"].lower()
        tracking=i["tracking_code"].lower()
        full_name=first_name+" "+last_name
        if (question in first_name or question in last_name or question in tracking):
            results.append(i)
    return results
def check_server():
    try:
        respond=requests.get(url=f"{base}/health",timeout=3)
        if respond.status_code==200:
            if respond.json().get("status")=="online":
                return True
        return False
    except requests.exceptions.RequestException:
        return False