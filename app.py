from flask import Flask, render_template, request, redirect, session, flash,jsonify
import mysql.connector
from mysql.connector import connection
import json
from datetime import datetime

from werkzeug.utils import secure_filename
import uuid

import pdfplumber
from dotenv import load_dotenv
import os
load_dotenv()
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

from openai import OpenAI
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


from flask_mail import Mail, Message
import pyotp
import qrcode
import io
import base64

app = Flask(__name__)



app.secret_key = "Ghana@123"
UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'gif'}

# Email configuration
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'ghana19183@gmail.com' 
app.config['MAIL_PASSWORD'] = 'frck kuop wnjf hxev'
app.config['MAIL_DEFAULT_SENDER'] = 'noreply@resumebuilder.com'

mail = Mail(app)

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# MySQL connection
db = mysql.connector.connect(
    host='localhost',
    user='root',
    password='Ghana@1230',
    database='resume_maker'
)
cursor = db.cursor()

# Ensure password_resets table exists for storing reset tokens
try:
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS password_resets (
        id INT AUTO_INCREMENT PRIMARY KEY,
        email VARCHAR(255),
        token VARCHAR(255),
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)
    db.commit()
except Exception:
    pass

@app.route("/")
def home():
    return render_template("welcome.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        # generate TOTP secret and QR for Google Authenticator
        try:
            secret = pyotp.random_base32()
            totp = pyotp.TOTP(secret)
            # provisioning uri uses email as account name
            provisioning_uri = totp.provisioning_uri(name=email, issuer_name="Resume Builder")

            # generate QR code as data uri
            qr_img = qrcode.make(provisioning_uri)
            buf = io.BytesIO()
            qr_img.save(buf, format='PNG')
            buf.seek(0)
            img_b64 = base64.b64encode(buf.read()).decode('ascii')
            qr_data_uri = f"data:image/png;base64,{img_b64}"

            # store pending user in session until verification
            session['pending_user'] = {'name': name, 'email': email, 'password': password, 'secret': secret}

            return render_template('register_verify.html', qr_data_uri=qr_data_uri, provisioning_uri=provisioning_uri, secret=secret)
        except Exception as e:
            flash(f"Error preparing authenticator setup: {e}", "danger")

    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        cursor.execute("SELECT id, name, password FROM users WHERE email = %s", (email,))
        user = cursor.fetchone()

        if user and user[2] == password:
            session["user_id"] = user[0]
            session["user_name"] = user[1]
            # remember email in session for UI
            session['user_email'] = email
            # ensure last_login column exists (best-effort)
            try:
                cursor.execute("ALTER TABLE users ADD COLUMN last_login DATETIME NULL")
            except Exception:
                pass
            # update last_login and read it back
            try:
                cursor.execute("UPDATE users SET last_login = NOW() WHERE id = %s", (user[0],))
                db.commit()
            except Exception:
                db.rollback()
            try:
                cursor.execute("SELECT last_login FROM users WHERE id = %s", (user[0],))
                lr = cursor.fetchone()
                session['last_login'] = lr[0].strftime('%Y-%m-%d %H:%M:%S') if lr and lr[0] else None
            except Exception:
                session['last_login'] = None
            flash("Login successful!", "success")
            return redirect("/")
        else:
            flash("Invalid email or password!", "danger")

    return render_template("login.html")


@app.route('/verify-signup', methods=['GET', 'POST'])
def verify_signup():
    pending = session.get('pending_user')
    if not pending:
        flash('No pending signup found. Please sign up first.', 'warning')
        return redirect('/signup')

    if request.method == 'POST':
        code = request.form.get('code', '').strip()
        secret = pending.get('secret')
        try:
            totp = pyotp.TOTP(secret)
            # allow a small time drift (2 steps = ~60s)
            verified = totp.verify(code, valid_window=2)
            app.logger.debug(f"TOTP verify attempt for {pending.get('email')}: code={code} verified={verified}")
            if verified:
                # try to add totp_secret column if missing (safe attempt)
                try:
                    cursor.execute("ALTER TABLE users ADD COLUMN totp_secret VARCHAR(128)")
                except Exception:
                    pass

                # ensure created_at column exists
                try:
                    cursor.execute("ALTER TABLE users ADD COLUMN created_at DATETIME DEFAULT CURRENT_TIMESTAMP")
                except Exception:
                    pass

                # insert user with totp secret
                try:
                    cursor.execute(
                        "INSERT INTO users (name, email, password, totp_secret, created_at) VALUES (%s, %s, %s, %s, %s)",
                        (pending.get('name'), pending.get('email'), pending.get('password'), secret, datetime.now())
                    )
                    db.commit()
                    user_id = cursor.lastrowid
                    session.pop('pending_user', None)
                    # auto-login the user after successful verification
                    session['user_id'] = user_id
                    session['user_name'] = pending.get('name')
                    flash('Signup complete — authenticator linked. You are now logged in.', 'success')
                    return redirect('/')
                except mysql.connector.Error as e:
                    flash('Signup failed: ' + str(e), 'danger')
                    return redirect('/signup')
            else:
                flash('Invalid code. Please try again.', 'danger')
        except Exception as e:
            flash('Verification error: ' + str(e), 'danger')

    # GET or failed POST: show verify page again with a fallback
    # regenerate QR if possible
    try:
        secret = pending.get('secret')
        provisioning_uri = pyotp.TOTP(secret).provisioning_uri(name=pending.get('email'), issuer_name='Resume Builder')
        qr_img = qrcode.make(provisioning_uri)
        buf = io.BytesIO()
        qr_img.save(buf, format='PNG')
        buf.seek(0)
        img_b64 = base64.b64encode(buf.read()).decode('ascii')
        qr_data_uri = f"data:image/png;base64,{img_b64}"
    except Exception:
        qr_data_uri = None

    return render_template('register_verify.html', qr_data_uri=qr_data_uri, provisioning_uri=provisioning_uri if 'provisioning_uri' in locals() else None, secret=secret if 'secret' in locals() else None)
@app.route("/features")
def features():
    return render_template("features.html")

@app.route("/resume")
def resume():
    # Ensure template has a `resume` context (empty) so form rendering doesn't fail
    return render_template("reume.html", resume={}, edit=False)


@app.route('/edit-resume/<int:resume_id>')
def edit_resume(resume_id):
    if 'user_id' not in session:
        flash('Please login to edit resumes.', 'danger')
        return redirect('/login')
    try:
        cursor.execute("SELECT data FROM resumes WHERE id = %s AND user_id = %s", (resume_id, session['user_id']))
        row = cursor.fetchone()
        if not row:
            flash('Resume not found or access denied.', 'danger')
            return redirect('/history')
        resume_data = json.loads(row[0])
        return render_template('reume.html', resume=resume_data, edit=True, resume_id=resume_id)
    except Exception as e:
        flash('Error loading resume: ' + str(e), 'danger')
        return redirect('/history')


@app.route('/update-resume/<int:resume_id>', methods=['POST'])
def update_resume(resume_id):
    if 'user_id' not in session:
        flash('Please login to update a resume.', 'danger')
        return redirect('/login')

    def _parse_list_field(name):
        v = request.form.get(name, '')
        if not v:
            return []
        try:
            parsed = json.loads(v)
            if isinstance(parsed, list):
                return parsed
        except Exception:
            pass
        return [v]

    # build resume data (same fields as create_resume)
    resume_data = {
        'firstName': request.form.get('firstName', ''),
        'lastName': request.form.get('lastName', ''),
        'email': request.form.get('email', ''),
        'title': request.form.get('title', ''),
        'phone': request.form.get('phone', ''),
        'location': request.form.get('location', ''),
        'experience': request.form.get('experience', ''),
        'about': request.form.get('about', ''),
        'projects': _parse_list_field('projects'),
        'internships': _parse_list_field('internships'),
        'certificates': _parse_list_field('certificates'),
        'experiences': [],
        'links': [],
        'education': _parse_list_field('education'),
        'linked': request.form.get('linked', ''),
        'github': request.form.get('github', ''),
        'skills': [],
        'template': request.form.get('template', 'desgin1')
    }

    # file upload
    if 'photo' in request.files:
        file = request.files['photo']
        if file and file.filename:
            ext = secure_filename(file.filename).split('.')[-1]
            if ext.lower() in ALLOWED_EXTENSIONS:
                unique_name = f"{uuid.uuid4()}.{ext}"
                filepath = os.path.join(UPLOAD_FOLDER, unique_name)
                file.save(filepath)
                resume_data['photo'] = f"/{filepath}"

    # parse experiences & links
    try:
        exp_str = request.form.get('experiences', '')
        if exp_str:
            parsed_exp = json.loads(exp_str)
            if isinstance(parsed_exp, list):
                resume_data['experiences'] = parsed_exp
    except Exception:
        pass

    try:
        links_str = request.form.get('links', '')
        if links_str:
            parsed_links = json.loads(links_str)
            if isinstance(parsed_links, list):
                resume_data['links'] = parsed_links
    except Exception:
        pass

    # skills
    try:
        skills_str = request.form.get('skills', '[]')
        resume_data['skills'] = json.loads(skills_str)
    except Exception:
        resume_data['skills'] = []

    # save update
    try:
        resume_json = json.dumps(resume_data)
        cursor.execute("UPDATE resumes SET data = %s, title = %s WHERE id = %s AND user_id = %s", (
            resume_json,
            resume_data['firstName'] + ' ' + resume_data['lastName'],
            resume_id,
            session['user_id']
        ))
        db.commit()
        flash('Resume updated successfully!', 'success')
        return redirect(f"/view-resume/{resume_id}")
    except Exception as e:
        db.rollback()
        flash('Error updating resume: ' + str(e), 'danger')
        return redirect('/history')

@app.route("/create-resume", methods=["POST"])
def create_resume():
    # Check if user is logged in
    if 'user_id' not in session:
        flash("Please login to create a resume.", "danger")
        return redirect("/login")
    
    # Collect form data
    skills_str = request.form.get('skills', '[]')
    try:
        skills_list = json.loads(skills_str)
    except:
        skills_list = []
    
    # parse projects/internships/certificates which may be sent as JSON arrays
    def _parse_list_field(name):
        v = request.form.get(name, '')
        if not v:
            return []
        try:
            parsed = json.loads(v)
            if isinstance(parsed, list):
                return parsed
        except Exception:
            pass
        # fallback: return single string as single-item list
        return [v]

    resume_data = {
        'firstName': request.form.get('firstName', ''),
        'lastName': request.form.get('lastName', ''),
        'email': request.form.get('email', ''),
        'title': request.form.get('title', ''),
        'phone': request.form.get('phone', ''),
        'location': request.form.get('location', ''),
        'experience': request.form.get('experience', ''),
        'about': request.form.get('about', ''),
        'projects': _parse_list_field('projects'),
        'internships': _parse_list_field('internships'),
        'certificates': _parse_list_field('certificates'),
        # experiences sent as JSON from the form (array of objects)
        'experiences': [],
        # additional links (array of {label,url})
        'links': [],
        'education': _parse_list_field('education'),
        'linked': request.form.get('linked', ''),
        'github': request.form.get('github', ''),
        'skills': skills_list,
        'template': request.form.get('template', 'desgin1')
    }
    
    # Handle file upload if provided
    if 'photo' in request.files:
        file = request.files['photo']
        if file and file.filename:
            ext = secure_filename(file.filename).split('.')[-1]
            if ext.lower() in ALLOWED_EXTENSIONS:
                unique_name = f"{uuid.uuid4()}.{ext}"
                filepath = os.path.join(UPLOAD_FOLDER, unique_name)
                file.save(filepath)
                resume_data['photo'] = f"/{filepath}"

    
    # Save to database
    try:
        # parse experiences JSON if present
        exp_str = request.form.get('experiences', '')
        if exp_str:
            try:
                parsed_exp = json.loads(exp_str)
                if isinstance(parsed_exp, list):
                    resume_data['experiences'] = parsed_exp
            except Exception:
                pass

        # parse links JSON if present
        links_str = request.form.get('links', '')
        if links_str:
            try:
                parsed_links = json.loads(links_str)
                if isinstance(parsed_links, list):
                    resume_data['links'] = parsed_links
            except Exception:
                pass

        resume_json = json.dumps(resume_data)
        cursor.execute(
            "INSERT INTO resumes (user_id, title, data, created_at) VALUES (%s, %s, %s, %s)",
            (session['user_id'], 
             resume_data['firstName'] + ' ' + resume_data['lastName'],
             resume_json,
             datetime.now())
        )
        db.commit()
        resume_id = cursor.lastrowid
        flash("Resume saved successfully!", "success")
    except Exception as e:
        db.rollback()
        flash(f"Error saving resume: {str(e)}", "danger")
        return redirect("/resume")
    
    template_name = f"{resume_data.get('template','desgin1')}.html"
    try:
        return render_template(template_name, resume=resume_data, resume_id=resume_id, now=datetime.now())
    except Exception:
        return render_template("desgin1.html", resume=resume_data, resume_id=resume_id, now=datetime.now())


@app.route('/_debug/last-resume')
def debug_last_resume():
    # Temporary debug route: returns the most recent resume JSON for the logged-in user
    if 'user_id' not in session:
        return jsonify({'error': 'login required'}), 401
    try:
        cursor.execute(
            "SELECT data FROM resumes WHERE user_id = %s ORDER BY created_at DESC LIMIT 1",
            (session['user_id'],)
        )
        row = cursor.fetchone()
        if not row:
            return jsonify({'error': 'no resume found'}), 404
        # row[0] is stored JSON string
        return app.response_class(row[0], mimetype='application/json')
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route("/history")
def history():
    if 'user_id' not in session:
        flash("Please login to view your resume history.", "danger")
        return redirect("/login")
    
    try:
        cursor.execute(
            "SELECT id, title, created_at FROM resumes WHERE user_id = %s ORDER BY created_at DESC",
            (session['user_id'],)
        )
        resumes = cursor.fetchall()
        resume_list = [{'id': r[0], 'title': r[1], 'created_at': r[2]} for r in resumes]
    except Exception as e:
        flash(f"Error fetching resumes: {str(e)}", "danger")
        resume_list = []
    
    return render_template("history.html", resumes=resume_list)

@app.route("/view-resume/<int:resume_id>")
def view_resume(resume_id):
    if 'user_id' not in session:
        flash("Please login to view resumes.", "danger")
        return redirect("/login")
    
    try:
        cursor.execute(
            "SELECT data FROM resumes WHERE id = %s AND user_id = %s",
            (resume_id, session['user_id'])
        )
        result = cursor.fetchone()
        if result:
            resume_data = json.loads(result[0])
            tmpl = resume_data.get('template','desgin1')
            template_name = f"{tmpl}.html"
            try:
                return render_template(template_name, resume=resume_data, resume_id=resume_id, now=datetime.now())
            except Exception:
                return render_template("desgin1.html", resume=resume_data, resume_id=resume_id, now=datetime.now())
        else:
            flash("Resume not found.", "danger")
            return redirect("/history")
    except Exception as e:
        flash(f"Error loading resume: {str(e)}", "danger")
        return redirect("/history")

@app.route("/download-resume/<int:resume_id>")
def download_resume(resume_id):
    if 'user_id' not in session:
        flash("Please login to download resumes.", "danger")
        return redirect("/login")
    
    try:
        cursor.execute(
            "SELECT data, title FROM resumes WHERE id = %s AND user_id = %s",
            (resume_id, session['user_id'])
        )
        result = cursor.fetchone()
        if result:
            
            
            return redirect(f"/view-resume/{resume_id}")
        else:
            flash("Resume not found.", "danger")
            return redirect("/history")
    except Exception as e:
        flash(f"Error downloading resume: {str(e)}", "danger")
        return redirect("/history")

@app.route("/desgin1")
def desgin1():
    return render_template("desgin1.html")
@app.route("/delete-resume/<int:resume_id>", methods=["DELETE", "POST"])
def delete_resume(resume_id):
    if 'user_id' not in session:
        return {"error": "Unauthorized"}, 401
    
    try:
        cursor.execute(
            "DELETE FROM resumes WHERE id = %s AND user_id = %s",
            (resume_id, session['user_id'])
        )
        db.commit()
        return {"message": "Resume deleted successfully"}, 200
    except Exception as e:
        db.rollback()
        return {"error": f"Error: {str(e)}"}, 500

@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect("/login")


@app.route('/forgot-password', methods=['POST'])
def forgot_password():
    email = request.form.get('email')
    if not email:
        flash('Please provide an email address.', 'danger')
        return redirect('/login')
    try:
        cursor.execute("SELECT id, name FROM users WHERE email = %s", (email,))
        user = cursor.fetchone()
        # Do not reveal whether the email exists for privacy — always respond the same
        if user:
            token = str(uuid.uuid4())
            # persist token
            try:
                cursor.execute("INSERT INTO password_resets (email, token) VALUES (%s, %s)", (email, token))
                db.commit()
            except Exception:
                db.rollback()
            reset_link = request.url_root.rstrip('/') + '/reset-password?token=' + token + '&email=' + email
            try:
                msg = Message(subject="Resume Builder — Password reset", recipients=[email],
                              body=f"Hi,\n\nClick the link to reset your password:\n{reset_link}\n\nIf you didn't request this, please ignore this message.")
                mail.send(msg)
            except Exception:
                app.logger.exception('Failed to send reset email')
        flash('If this email is registered, a password reset link has been sent.', 'info')
        return redirect('/login')
    except Exception as e:
        app.logger.exception('Forgot password handler error')
        flash('Unable to process password reset right now. Please try again later.', 'danger')
        return redirect('/login')

@app.route("/send-contact", methods=["POST"])
def send_contact():
    try:
        data = request.get_json() or {}
        name = data.get('name')
        email = data.get('email')
        message = data.get('message')

        if not all([name, email, message]):
            return {'error': 'All fields are required'}, 400

        admin_recipient = 'admin@resumebuilder.com'
        msg = Message(
            subject=f"Contact Form Submission from {name}",
            recipients=[admin_recipient],
            body=f"""
New contact form submission:

Name: {name}
Email: {email}
Message: {message}
"""
        )

        # Confirmation to user
        msg_confirm = Message(
            subject="We received your message",
            recipients=[email],
            body=f"""
Hi {name},

Thank you for contacting Resume Builder. We received your message and will get back to you within 24 hours.

Best regards,
The Resume Builder Team
"""
        )

        mail.send(msg)
        mail.send(msg_confirm)

        return {'message': 'Message sent successfully'}, 200
    except Exception as e:
        return {'error': str(e)}, 500
        
        
        
        
def extract_text_from_pdf(file):
    import pdfplumber

    text = ""
    try:
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
        return text
    except Exception as e:
        # Could be pdfminer/pdfplumber parsing error or invalid file — log and return None
        try:
            app.logger.debug(f"PDF parse error: {e}")
        except Exception:
            pass
        return None

@app.route("/ats-check", methods=["GET", "POST"])
def ats_check():
    if request.method == "GET":
        return render_template("ats.html")

    resume_file = request.files.get("resume")
    job_description = request.form.get("job_description")

    if not resume_file or not job_description:
        return render_template(
            "ats.html",
            error="Please upload resume and job description"
        )

    resume_text = extract_text_from_pdf(resume_file)
    if not resume_text:
        return render_template('ats.html', error='Could not extract text from uploaded file — please upload a valid PDF resume.')

    prompt = f"""
You are a real Applicant Tracking System (ATS).

SCORING LOGIC (VERY IMPORTANT):
- Start score at 100
- Deduct points only for missing or weak matches
- Keyword match = 50 points
- Skills relevance = 30 points
- Formatting & clarity = 20 points
- Do NOT give extremely low scores unless resume is totally unrelated

STRICT OUTPUT FORMAT:
SCORE: <number between 0 and 100>
FEEDBACK: <short explanation>

Resume:
{resume_text}

Job Description:
{job_description}
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2
        )

        result = response.choices[0].message.content.strip()

        score = ""
        feedback = ""

        for line in result.splitlines():
            if line.startswith("SCORE:"):
                score = line.replace("SCORE:", "").strip()
            elif line.startswith("FEEDBACK:"):
                feedback = line.replace("FEEDBACK:", "").strip()

        # ✅ Normalize score (IMPORTANT FIX)
        try:
            score = int(score)
            if score < 30:
                score += 30   # prevent fake 10% scores
        except:
            score = 55

        return render_template(
            "ats.html",
            score=score,
            feedback=feedback
        )

    except Exception as e:
        return render_template(
            "ats.html",
            error=f"Error occurred: {str(e)}"
        )


@app.route('/reset-password', methods=['GET', 'POST'])
def reset_password():
    if request.method == 'GET':
        token = request.args.get('token')
        email = request.args.get('email')
        if not token or not email:
            flash('Invalid password reset link.', 'danger')
            return redirect('/login')
        try:
            cursor.execute("SELECT id, created_at FROM password_resets WHERE email = %s AND token = %s", (email, token))
            row = cursor.fetchone()
            if not row:
                flash('Invalid or expired reset link.', 'danger')
                return redirect('/login')
            return render_template('reset_password.html', token=token, email=email)
        except Exception:
            flash('Invalid or expired reset link.', 'danger')
            return redirect('/login')

    # POST: process password reset
    token = request.form.get('token')
    email = request.form.get('email')
    newpw = request.form.get('password')
    if not all([token, email, newpw]):
        flash('Missing data to reset password.', 'danger')
        return redirect('/login')
    try:
        cursor.execute("SELECT id FROM password_resets WHERE email = %s AND token = %s", (email, token))
        row = cursor.fetchone()
        if not row:
            flash('Invalid or expired reset link.', 'danger')
            return redirect('/login')
        # Update password
        cursor.execute("UPDATE users SET password = %s WHERE email = %s", (newpw, email))
        cursor.execute("DELETE FROM password_resets WHERE id = %s", (row[0],))
        db.commit()
        flash('Password reset successful. You can now login.', 'success')
        return redirect('/login')
    except Exception as e:
        db.rollback()
        app.logger.exception('Reset password failed')
        flash('Unable to reset password. Please try again later.', 'danger')
        return redirect('/login')


if __name__ == "__main__":
    app.run(debug=True, use_reloader=True)
