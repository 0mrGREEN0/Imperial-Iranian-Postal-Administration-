from flask import jsonify,Flask,request
from storage import load_packages
from package_manager import register_package,save_packages
app=Flask(__name__)
@app.route("/health",methods=["GET"])
def healthy():
    return jsonify({"status":"online"})
@app.route("/packages",methods=["GET"])
def get_all_packages():
    packages=load_packages()
    return jsonify(packages)
@app.route("/packages/<tracking_code>", methods=["GET"])
def get_package(tracking_code):
    packages = load_packages()
    for i in packages:
        if str(i["tracking_code"])==tracking_code:
            return jsonify(i)
    return jsonify({"message":"Package Not Found"}),404
@app.route("/packages",methods=["POST"])
def creat_package():
    data=request.get_json()
    first_name=data.get("first_name")
    last_name=data.get("last_name")
    tracking_code=data.get("tracking_code")
    carrier=data.get("carrier")
    status=data.get("status")
    if not first_name or not last_name or not tracking_code or not carrier or not status:
        return jsonify({"message":"Missing Required Fields!"}),400
    if not tracking_code.isdigit() or len(tracking_code)!=10:
        return jsonify({"message":"Invalid Tracking Code"}),400
    result=register_package(first_name,last_name,tracking_code,carrier,status)
    if not result:
        return jsonify({"message":"Tracking Code Already Exists"}),409
    return jsonify({"message":"Package Created Successfully"}),201
@app.route("/packages/<tracking_code>", methods=["PUT"])
def update_package(tracking_code):
    data=request.get_json()
    new_status=data.get("status")
    if not new_status:
        return jsonify({"message":"Status Is Required"}),400
    packages=load_packages()
    for i in packages:
        if str(i["tracking_code"]).strip()==tracking_code.strip():
            i["status"]=new_status
            save_packages(packages)
            return jsonify({"message":"Package Updated Successfully","package":i}),200
    return jsonify({"message":"Package Not Found"}),404
@app.route("/packages/<tracking_code>", methods=["DELETE"])
def delete_package(tracking_code):
    packages=load_packages()
    updated_packages=[]
    for package in packages:
        if str(package["tracking_code"]).strip()!=tracking_code.strip():
            updated_packages.append(package)
    if len(packages)==len(updated_packages):
        return jsonify({"message": "Package Not Found"}),404
    save_packages(updated_packages)
    return jsonify({"message": "Package Deleted Successfully"}),200
if __name__=="__main__":
    app.run(debug=True)