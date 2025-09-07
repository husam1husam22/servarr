from flask import Flask, request, jsonify

app = Flask(__name__)

# قاعدة بيانات بسيطة لتجربة (ممكن تستبدلها بـ Firestore)
valid_passwords = {
    "pas123": True,
    "pas221": True,
    "pas555": True
}

# حفظ المستخدمين الذين استعملوا كلمة المرور (One-Time Use)
used_passwords = set()

@app.route("/check_password", methods=["POST"])
def check_password():
    data = request.get_json()

    if not data or "password" not in data:
        return jsonify({"success": False, "message": "الطلب غير صحيح"}), 400

    password = data["password"]

    # تحقق من كلمة المرور
    if password in valid_passwords and valid_passwords[password]:
        if password in used_passwords:
            return jsonify({"success": False, "message": "تم استخدام كلمة المرور من قبل ❌"})
        else:
            used_passwords.add(password)
            return jsonify({"success": True, "message": "تم تسجيل الدخول بنجاح ✅"})
    else:
        return jsonify({"success": False, "message": "كلمة المرور غير صحيحة ❌"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
