from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import joblib
import numpy as np
from datetime import datetime
import re

app = Flask(__name__)
app.secret_key = 'super_secret_key_change_this'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///pashu.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# ---------- ML Models ----------
try:
    disease_model = joblib.load('disease_model.pkl')
    milk_model = joblib.load('milk_predictor_model.pkl')
except:
    disease_model = milk_model = None

# ---------- Database Models ----------
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class MilkRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    animal = db.Column(db.String(20), nullable=False, default='cow')
    date = db.Column(db.Date, nullable=False)
    time_slot = db.Column(db.String(10))
    liters = db.Column(db.Float)
    price_per_liter = db.Column(db.Float)
    total_amount = db.Column(db.Float)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

class FeedRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    animal = db.Column(db.String(20), nullable=False, default='cow')
    date = db.Column(db.Date, nullable=False)
    sarki_penda_kg = db.Column(db.Float, default=0)
    sarki_penda_rate = db.Column(db.Float, default=0)
    khapari_penda_kg = db.Column(db.Float, default=0)
    khapari_penda_rate = db.Column(db.Float, default=0)
    maka_chunni_kg = db.Column(db.Float, default=0)
    maka_chunni_rate = db.Column(db.Float, default=0)
    harbhara_bhusa_kg = db.Column(db.Float, default=0)
    harbhara_bhusa_rate = db.Column(db.Float, default=0)
    total_cost = db.Column(db.Float)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

class DiseaseHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    animal = db.Column(db.String(20))
    symptoms = db.Column(db.String(200))
    predicted_disease = db.Column(db.String(100))
    cure = db.Column(db.String(200))
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

with app.app_context():
    db.drop_all()
    db.create_all()
    print("✅ डेटाबेस रिसेट केला. नवीन टेबल्स तयार झाली.")

# ---------- Helper Functions ----------
def get_selected_animals():
    return session.get('selected_animals', ['cow'])

def get_total_milk_by_animal(user_id, animal, date=None):
    if date is None:
        date = datetime.utcnow().date()
    records = MilkRecord.query.filter_by(user_id=user_id, animal=animal, date=date).all()
    return sum(r.liters for r in records)

def get_total_feed_by_animal(user_id, animal, date=None):
    if date is None:
        date = datetime.utcnow().date()
    rec = FeedRecord.query.filter_by(user_id=user_id, animal=animal, date=date).first()
    if rec:
        return {
            'sarki': rec.sarki_penda_kg,
            'khapari': rec.khapari_penda_kg,
            'maka': rec.maka_chunni_kg,
            'harbhara': rec.harbhara_bhusa_kg,
            'total_cost': rec.total_cost
        }
    return {'sarki':0, 'khapari':0, 'maka':0, 'harbhara':0, 'total_cost': 0}

def get_health_status(animal, today_milk, total_feed_kg):
    expected_milk = {'cow':12, 'buffalo':8, 'goat':2}[animal]
    expected_feed = {'cow':50, 'buffalo':60, 'goat':20}[animal]
    if today_milk < expected_milk * 0.7 or today_milk > expected_milk * 1.3 or total_feed_kg < expected_feed * 0.5 or total_feed_kg > expected_feed * 1.5:
        return "🔴 रोगी (काळजी घ्या)"
    else:
        return "🟢 निरोगी"

# ---------- Routes ----------
@app.route('/')
def home():
    if 'user_id' in session:
        return redirect(url_for('index_page'))
    return redirect(url_for('login'))

@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            return render_template('register.html', error="वैध ईमेल पत्ता टाका.")
        temp_domains = ['tempmail.com', 'guerrillamail.com', '10minutemail.com']
        if any(email.endswith('@'+d) for d in temp_domains):
            return render_template('register.html', error="कृपया वास्तविक ईमेल वापरा.")
        if User.query.filter_by(email=email).first():
            return render_template('register.html', error="ईमेल आधीच नोंदणीकृत आहे.")
        hashed = generate_password_hash(password)
        new_user = User(name=name, email=email, password_hash=hashed)
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password_hash, password):
            session['user_id'] = user.id
            session['user_name'] = user.name
            return redirect(url_for('index_page'))
        else:
            return render_template('login.html', error="अयोग्य ईमेल किंवा पासवर्ड")
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/index')
def index_page():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('index.html')

@app.route('/save_selected_animals', methods=['POST'])
def save_selected_animals():
    data = request.get_json()
    animals = data.get('animals', [])
    if len(animals) > 3:
        animals = animals[:3]
    session['selected_animals'] = animals
    return jsonify({'status': 'ok'})

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    selected_animals = get_selected_animals()
    user_id = session['user_id']
    stats = []
    for animal in selected_animals:
        today_milk = get_total_milk_by_animal(user_id, animal)
        feed_dict = get_total_feed_by_animal(user_id, animal)
        total_feed_kg = feed_dict['sarki'] + feed_dict['khapari'] + feed_dict['maka'] + feed_dict['harbhara']
        health = get_health_status(animal, today_milk, total_feed_kg)
        feed_str = f"सरकी: {feed_dict['sarki']}kg, खापरी: {feed_dict['khapari']}kg, मका: {feed_dict['maka']}kg, हरबरा: {feed_dict['harbhara']}kg"
        stats.append({
            'animal': animal,
            'animal_name': {'cow':'गाय', 'buffalo':'म्हैस', 'goat':'शेळी'}[animal],
            'milk': today_milk,
            'feed': feed_str,
            'health': health,
            'image': url_for('static', filename=f'images/{animal}.jpg')
        })
    # 🔽 Important: pass selected_animals to the template
    return render_template('dashboard.html', stats=stats, selected_animals=selected_animals)

@app.route('/gotha')
def gotha():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    selected_animals = get_selected_animals()
    return render_template('gotha.html', selected_animals=selected_animals)

@app.route('/khady')
def khady():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    selected_animals = get_selected_animals()
    return render_template('khady.html', selected_animals=selected_animals)

@app.route('/doodh')
def doodh():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    selected_animals = get_selected_animals()
    return render_template('doodh.html', selected_animals=selected_animals)

@app.route('/nirikshan')
def nirikshan():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    selected_animals = get_selected_animals()
    return render_template('nirikshan.html', selected_animals=selected_animals)

@app.route('/dairy_location')
def dairy():
    return render_template('dairy_location.html')

@app.route('/hospital')
def hospital():
    return render_template('hospital.html')

@app.route('/disease')
def disease():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    selected_animals = get_selected_animals()
    return render_template('disease.html', selected_animals=selected_animals)

@app.route('/contact')
def contact_page():
    return render_template('contact.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/history')
def history():
    return render_template('history.html')

# ---------- API endpoints ----------
@app.route('/save_milk_record', methods=['POST'])
def save_milk():
    if 'user_id' not in session:
        return jsonify({'error': 'लॉगिन आवश्यक'}), 401
    data = request.get_json()
    date = datetime.strptime(data['date'], '%Y-%m-%d').date()
    record = MilkRecord(
        user_id=session['user_id'],
        animal=data['animal'],
        date=date,
        time_slot=data['slot'],
        liters=data['liters'],
        price_per_liter=data['price'],
        total_amount=data['liters'] * data['price']
    )
    db.session.add(record)
    db.session.commit()
    return jsonify({'success': True})

@app.route('/save_feed_record', methods=['POST'])
def save_feed():
    if 'user_id' not in session:
        return jsonify({'error': 'लॉगिन आवश्यक'}), 401
    data = request.get_json()
    date = datetime.strptime(data['date'], '%Y-%m-%d').date()
    total = (data['sarki_kg']*data['sarki_rate'] +
             data['khapari_kg']*data['khapari_rate'] +
             data['maka_kg']*data['maka_rate'] +
             data['harbhara_kg']*data['harbhara_rate'])
    record = FeedRecord(
        user_id=session['user_id'],
        animal=data['animal'],
        date=date,
        sarki_penda_kg=data['sarki_kg'],
        sarki_penda_rate=data['sarki_rate'],
        khapari_penda_kg=data['khapari_kg'],
        khapari_penda_rate=data['khapari_rate'],
        maka_chunni_kg=data['maka_kg'],
        maka_chunni_rate=data['maka_rate'],
        harbhara_bhusa_kg=data['harbhara_kg'],
        harbhara_bhusa_rate=data['harbhara_rate'],
        total_cost=total
    )
    db.session.add(record)
    db.session.commit()
    return jsonify({'success': True})

@app.route('/save_disease_history', methods=['POST'])
def save_disease_history():
    if 'user_id' not in session:
        return jsonify({'error': 'लॉगिन आवश्यक'}), 401
    data = request.get_json()
    history = DiseaseHistory(
        user_id=session['user_id'],
        animal=data['animal'],
        symptoms=data['symptoms'],
        predicted_disease=data['disease'],
        cure=data['cure']
    )
    db.session.add(history)
    db.session.commit()
    return jsonify({'success': True})

@app.route('/get_history_data')
def get_history():
    if 'user_id' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    user_id = session['user_id']
    
    milk_records = MilkRecord.query.filter_by(user_id=user_id).order_by(MilkRecord.date.desc()).all()
    feed_records = FeedRecord.query.filter_by(user_id=user_id).order_by(FeedRecord.date.desc()).all()
    disease_records = DiseaseHistory.query.filter_by(user_id=user_id).order_by(DiseaseHistory.timestamp.desc()).all()
    
    milk_list = [{'date': r.date.isoformat(), 'animal': r.animal, 'slot': r.time_slot, 'liters': r.liters, 'price': r.price_per_liter, 'total': r.total_amount} for r in milk_records]
    feed_list = [{'date': r.date.isoformat(), 'animal': r.animal, 'sarki_kg': r.sarki_penda_kg, 'khapari_kg': r.khapari_penda_kg, 'maka_kg': r.maka_chunni_kg, 'harbhara_kg': r.harbhara_bhusa_kg, 'total_cost': r.total_cost} for r in feed_records]
    disease_list = [{'animal': d.animal, 'symptoms': d.symptoms, 'disease': d.predicted_disease, 'cure': d.cure, 'date': d.timestamp.strftime('%Y-%m-%d %H:%M')} for d in disease_records]
    
    return jsonify({'milk': milk_list, 'feed': feed_list, 'disease': disease_list})

@app.route('/delete_history', methods=['POST'])
def delete_history():
    if 'user_id' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    data = request.get_json()
    type_ = data.get('type')
    animal = data.get('animal')
    date_str = data.get('date')
    user_id = session['user_id']
    
    if type_ == 'all':
        MilkRecord.query.filter_by(user_id=user_id).delete()
        FeedRecord.query.filter_by(user_id=user_id).delete()
        DiseaseHistory.query.filter_by(user_id=user_id).delete()
    elif type_ == 'animal' and animal:
        MilkRecord.query.filter_by(user_id=user_id, animal=animal).delete()
        FeedRecord.query.filter_by(user_id=user_id, animal=animal).delete()
        DiseaseHistory.query.filter_by(user_id=user_id, animal=animal).delete()
    elif type_ == 'date' and date_str:
        date = datetime.strptime(date_str, '%Y-%m-%d').date()
        MilkRecord.query.filter_by(user_id=user_id, date=date).delete()
        FeedRecord.query.filter_by(user_id=user_id, date=date).delete()
    db.session.commit()
    return jsonify({'success': True})

# ML APIs
@app.route('/predict_disease', methods=['POST'])
def predict_disease_api():
    if not disease_model: return jsonify({'error': 'मॉडेल नाही'})
    data = request.get_json()
    symptoms = [data.get('fever',0), data.get('cough',0), data.get('bodypain',0), data.get('blister',0), data.get('diarrhea',0)]
    pred = disease_model.predict([symptoms])[0]
    diseases = ['लंगडी ताप', 'पाय-तोंड रोग', 'स्तनदाह', 'गोवर', 'अतिसार']
    advices = {'लंगडी ताप':'पशुवैद्यक, लसीकरण','पाय-तोंड रोग':'अलगीकरण, लस','स्तनदाह':'प्रतिजैविक, पट्टी','गोवर':'अँटीबायोटिक्स','अतिसार':'ओआरएस, काळी माती'}
    return jsonify({'disease': diseases[pred], 'cure': advices[diseases[pred]]})

@app.route('/predict_milk', methods=['POST'])
def predict_milk_api():
    if not milk_model: return jsonify({'error': 'मॉडेल नाही'})
    data = request.get_json()
    pred = milk_model.predict([[data['age'], data['feed_quality'], data['hours']]])[0]
    return jsonify({'predicted_milk': round(pred,1)})

if __name__ == '__main__':
    app.run(debug=True, port=5000)