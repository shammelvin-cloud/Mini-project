import os
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash, abort
from werkzeug.security import generate_password_hash, check_password_hash
from dotenv import load_dotenv
import mysql.connector
from models import Ad, Category, Search
from hash_table import HashTable

load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "change-this-secret")
ad_index = HashTable(53)

def db():
    return mysql.connector.connect(host=os.getenv("DB_HOST","localhost"),
        user=os.getenv("DB_USER","root"), password=os.getenv("DB_PASSWORD",""),
        database=os.getenv("DB_NAME","classified_ads"))

def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in first.", "warning")
            return redirect(url_for("login"))
        return fn(*args, **kwargs)
    return wrapper

def admin_required(fn):
    @wraps(fn)
    @login_required
    def wrapper(*args, **kwargs):
        if session.get("role") != "admin": abort(403)
        return fn(*args, **kwargs)
    return wrapper

def to_ad(row):
    return Ad(row["ad_id"], row["advertiser_id"], row["category_id"], row["title"],
        row["description"], row["price"], row["location"], row["contact"],
        row.get("image_url"), row.get("category_name"), row.get("advertiser_name"),
        row.get("advertiser_email"))

def all_ads():
    con=db(); cur=con.cursor(dictionary=True)
    cur.execute("""SELECT a.*, c.name category_name, u.name advertiser_name,
                   u.email advertiser_email FROM advertisements a
                   JOIN categories c ON c.category_id=a.category_id
                   JOIN users u ON u.user_id=a.advertiser_id ORDER BY a.created_at DESC""")
    ads=[to_ad(r) for r in cur.fetchall()]
    cur.close(); con.close()
    ad_index.clear()
    for ad in ads: ad_index.insert(ad.ad_id, ad)
    return ads

def categories():
    con=db(); cur=con.cursor(dictionary=True)
    cur.execute("SELECT category_id,name FROM categories ORDER BY name")
    result=[Category(r["category_id"],r["name"]) for r in cur.fetchall()]
    cur.close(); con.close()
    return result

@app.route("/")
def index():
    try:
        ads=all_ads(); cats=categories()
        q=request.args.get("q","").strip()
        cat=request.args.get("category","")
        results=Search(ads).search(q,cat)
        return render_template("index.html",ads=results,categories=cats,q=q,selected_category=cat)
    except mysql.connector.Error as e:
        return render_template("error.html",message=f"Database error: {e}"),500

@app.route("/register",methods=["GET","POST"])
def register():
    if request.method=="POST":
        name=request.form.get("name","").strip(); email=request.form.get("email","").strip().lower()
        password=request.form.get("password","")
        if not name or not email or len(password)<6:
            flash("Enter all details. Password must be at least 6 characters.","danger")
        else:
            con=db(); cur=con.cursor()
            try:
                cur.execute("INSERT INTO users(name,email,password_hash) VALUES(%s,%s,%s)",
                            (name,email,generate_password_hash(password)))
                con.commit(); flash("Account created. Please log in.","success")
                return redirect(url_for("login"))
            except mysql.connector.IntegrityError:
                flash("Email already registered.","danger")
            finally: cur.close(); con.close()
    return render_template("register.html")

@app.route("/login",methods=["GET","POST"])
def login():
    if request.method=="POST":
        con=db(); cur=con.cursor(dictionary=True)
        cur.execute("SELECT * FROM users WHERE email=%s",(request.form.get("email","").lower(),))
        user=cur.fetchone(); cur.close(); con.close()
        if user and check_password_hash(user["password_hash"],request.form.get("password","")):
            session.clear(); session.update(user_id=user["user_id"],name=user["name"],role=user["role"])
            return redirect(url_for("index"))
        flash("Invalid email or password.","danger")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear(); return redirect(url_for("index"))

@app.route("/post-ad",methods=["GET","POST"])
@login_required
def post_ad():
    cats=categories()
    if request.method=="POST":
        try:
            price=float(request.form["price"]); cat_id=int(request.form["category_id"])
            if price<0: raise ValueError
        except (ValueError,KeyError):
            flash("Enter a valid price and category.","danger")
            return render_template("post_ad.html",categories=cats)
        fields=[request.form.get(x,"").strip() for x in ("title","description","location","contact")]
        if not all(fields):
            flash("Please complete all required fields.","danger")
            return render_template("post_ad.html",categories=cats)
        con=db(); cur=con.cursor()
        title, description, location, contact = fields
        cur.execute("""INSERT INTO advertisements(advertiser_id,category_id,title,description,price,location,contact,image_url)
                       VALUES(%s,%s,%s,%s,%s,%s,%s,%s)""",
                    (session["user_id"],cat_id,title,description,price,location,contact,request.form.get("image_url","").strip() or None))
        con.commit(); cur.close(); con.close()
        all_ads(); flash("Advertisement published!","success")
        return redirect(url_for("my_ads"))
    return render_template("post_ad.html",categories=cats)

@app.route("/ad/<int:ad_id>")
def ad_details(ad_id):
    ad=ad_index.search(ad_id)
    if ad is None:
        con=db(); cur=con.cursor(dictionary=True)
        cur.execute("""SELECT a.*,c.name category_name,u.name advertiser_name,u.email advertiser_email
                       FROM advertisements a JOIN categories c ON c.category_id=a.category_id
                       JOIN users u ON u.user_id=a.advertiser_id WHERE a.ad_id=%s""",(ad_id,))
        row=cur.fetchone(); cur.close(); con.close()
        if not row: abort(404)
        ad=to_ad(row); ad_index.insert(ad_id,ad)
    return render_template("ad_details.html",ad=ad)

@app.route("/my-ads")
@login_required
def my_ads():
    con=db(); cur=con.cursor(dictionary=True)
    cur.execute("""SELECT a.*,c.name category_name,u.name advertiser_name,u.email advertiser_email
                   FROM advertisements a JOIN categories c ON c.category_id=a.category_id
                   JOIN users u ON u.user_id=a.advertiser_id WHERE a.advertiser_id=%s
                   ORDER BY a.created_at DESC""",(session["user_id"],))
    ads=[to_ad(r) for r in cur.fetchall()]; cur.close(); con.close()
    return render_template("my_ads.html",ads=ads)

@app.route("/delete-ad/<int:ad_id>",methods=["POST"])
@login_required
def delete_ad(ad_id):
    con=db(); cur=con.cursor()
    if session.get("role")=="admin":
        cur.execute("DELETE FROM advertisements WHERE ad_id=%s",(ad_id,))
    else:
        cur.execute("DELETE FROM advertisements WHERE ad_id=%s AND advertiser_id=%s",(ad_id,session["user_id"]))
    con.commit(); deleted=cur.rowcount; cur.close(); con.close()
    if deleted: ad_index.delete(ad_id); flash("Advertisement deleted.","success")
    else: flash("Ad not found or permission denied.","warning")
    return redirect(request.referrer or url_for("index"))

@app.route("/admin")
@admin_required
def admin():
    return render_template("admin.html",ads=all_ads())

@app.errorhandler(403)
def forbidden(e): return render_template("error.html",message="Access denied."),403
@app.errorhandler(404)
def missing(e): return render_template("error.html",message="Page or advertisement not found."),404

if __name__=="__main__":
    app.run(debug=True)
