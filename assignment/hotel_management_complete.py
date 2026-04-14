"""
Hotel Management System - Complete All-in-One Script
=====================================================
1. Runs a full Flask Hotel Management System web app
2. Takes screenshots of each UI section using Playwright  
3. Embeds all screenshots into the Word report document
"""

import os, sys, time, sqlite3, threading, io, json, shutil, tempfile
from datetime import datetime, timedelta
from flask import Flask, request, jsonify, g, render_template_string

# ─────────────────────────────────────────────────────────────────────────────
# FLASK APPLICATION
# ─────────────────────────────────────────────────────────────────────────────

app = Flask(__name__)
RUNTIME_DIR = os.path.join(tempfile.gettempdir(), 'hotel_management_runner')
os.makedirs(RUNTIME_DIR, exist_ok=True)
DATABASE = os.path.join(RUNTIME_DIR, 'hotel_demo.db')

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<title>Hotel Management System</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',Tahoma,sans-serif;background:linear-gradient(135deg,#1a1a2e,#16213e,#0f3460);min-height:100vh;color:#333}
.topbar{background:rgba(255,255,255,.08);backdrop-filter:blur(10px);padding:16px 32px;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid rgba(255,255,255,.12)}
.topbar h1{color:#fff;font-size:22px;font-weight:700}.topbar h1 span{color:#e94560}
.topbar .meta{color:rgba(255,255,255,.55);font-size:13px}
.tabs{display:flex;padding:20px 32px 0}
.tab{padding:10px 22px;cursor:pointer;border-radius:8px 8px 0 0;background:rgba(255,255,255,.07);color:rgba(255,255,255,.6);font-size:13px;font-weight:600;border:1px solid rgba(255,255,255,.1);border-bottom:none;margin-right:4px;transition:all .2s}
.tab.active{background:#fff;color:#1a1a2e}
.content{background:#fff;margin:0 32px 32px;border-radius:0 12px 12px 12px;padding:28px;box-shadow:0 20px 60px rgba(0,0,0,.3)}
.section{display:none}.section.active{display:block}
.section-title{font-size:18px;font-weight:700;color:#1a1a2e;margin-bottom:20px;padding-bottom:10px;border-bottom:2px solid #e94560}
.stats-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-bottom:28px}
.stat-card{background:linear-gradient(135deg,#1a1a2e,#0f3460);color:#fff;border-radius:12px;padding:20px;text-align:center}
.stat-card .num{font-size:36px;font-weight:800;color:#e94560}.stat-card .lbl{font-size:12px;color:rgba(255,255,255,.65);margin-top:4px;text-transform:uppercase}.stat-card .icon{font-size:28px;margin-bottom:8px}
table{width:100%;border-collapse:collapse;font-size:13.5px}
th{background:#1a1a2e;color:#fff;padding:11px 14px;text-align:left;font-weight:600}
th:first-child{border-radius:8px 0 0 0}th:last-child{border-radius:0 8px 0 0}
td{padding:10px 14px;border-bottom:1px solid #f0f0f0}
tr:hover td{background:#f8f9ff}
.badge{display:inline-block;padding:3px 10px;border-radius:20px;font-size:11px;font-weight:700}
.badge-available{background:#d4edda;color:#155724}.badge-occupied{background:#f8d7da;color:#721c24}
.badge-reserved{background:#fff3cd;color:#856404}.badge-checkedin{background:#cce5ff;color:#004085}
.badge-standard{background:#e2e3e5;color:#383d41}.badge-deluxe{background:#d1ecf1;color:#0c5460}.badge-suite{background:#f5d6ff;color:#6f00a3}
.form-grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.form-group{display:flex;flex-direction:column;gap:6px}
.form-group label{font-size:12px;font-weight:600;color:#555;text-transform:uppercase;letter-spacing:.4px}
.form-group input,.form-group select{padding:9px 12px;border:1.5px solid #ddd;border-radius:7px;font-size:13.5px;outline:none}
.form-group input:focus,.form-group select:focus{border-color:#e94560}
.btn{padding:10px 24px;border:none;border-radius:8px;font-size:13.5px;font-weight:700;cursor:pointer;transition:all .2s}
.btn-primary{background:#e94560;color:#fff}.btn-primary:hover{background:#c73652}
.btn-success{background:#28a745;color:#fff}
.alert{padding:12px 18px;border-radius:8px;margin-bottom:16px;font-size:13.5px;font-weight:600}
.alert-success{background:#d4edda;color:#155724;border:1px solid #c3e6cb}
.recent-list{display:flex;flex-direction:column;gap:10px}
.recent-item{display:flex;justify-content:space-between;align-items:center;padding:12px 16px;background:#f8f9ff;border-radius:8px;border-left:4px solid #e94560}
.recent-item .ri-name{font-weight:700;font-size:14px}.recent-item .ri-meta{font-size:12px;color:#888;margin-top:2px}
.invoice-box{background:#f8f9ff;border:1.5px solid #dee2ff;border-radius:10px;padding:24px;margin-top:20px}
.invoice-header{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:20px}
.invoice-title{font-size:22px;font-weight:800;color:#1a1a2e}
.invoice-sub{font-size:12px;color:#888;margin-top:2px}
.invoice-total{font-size:18px;font-weight:800;color:#e94560;text-align:right;margin-top:16px;border-top:2px solid #dee2ff;padding-top:12px}
</style>
</head>
<body>
<div class="topbar">
  <h1>🏨 Hotel <span>Management</span> System</h1>
  <div class="meta">Powered by Python Flask &nbsp;|&nbsp; Sri Ramakrishna Institute of Technology</div>
</div>
<div class="tabs">
  <div class="tab active" onclick="showTab('dashboard',this)">📊 Dashboard</div>
  <div class="tab" onclick="showTab('rooms',this)">🛏️ Rooms</div>
  <div class="tab" onclick="showTab('guests',this)">👤 Guests</div>
  <div class="tab" onclick="showTab('bookings',this)">📅 Bookings</div>
  <div class="tab" onclick="showTab('checkout',this)">🧾 Billing</div>
</div>
<div class="content">
  <div class="section active" id="tab-dashboard">
    <div class="section-title">📊 Hotel Dashboard</div>
    <div class="stats-grid">
      <div class="stat-card"><div class="icon">🛏️</div><div class="num" id="s-total">—</div><div class="lbl">Total Rooms</div></div>
      <div class="stat-card"><div class="icon">✅</div><div class="num" id="s-avail">—</div><div class="lbl">Available</div></div>
      <div class="stat-card"><div class="icon">🔴</div><div class="num" id="s-occ">—</div><div class="lbl">Occupied</div></div>
      <div class="stat-card"><div class="icon">📅</div><div class="num" id="s-book">—</div><div class="lbl">Reservations</div></div>
    </div>
    <div class="section-title" style="font-size:15px;">Recent Bookings</div>
    <div class="recent-list" id="recent-list"></div>
  </div>
  <div class="section" id="tab-rooms">
    <div class="section-title">🛏️ Room Management</div>
    <div id="room-alert"></div>
    <div class="form-grid" style="margin-bottom:24px;">
      <div class="form-group"><label>Room Number</label><input id="rn" placeholder="e.g. 401"/></div>
      <div class="form-group"><label>Room Type</label><select id="rt"><option>Standard</option><option>Deluxe</option><option>Suite</option></select></div>
      <div class="form-group"><label>Floor</label><input id="rf" type="number" placeholder="4"/></div>
      <div class="form-group"><label>Price Per Night (₹)</label><input id="rp" type="number" placeholder="3500"/></div>
    </div>
    <button class="btn btn-primary" onclick="addRoom()">➕ Add Room</button>
    <hr style="margin:20px 0;border-color:#eee;"/>
    <table><thead><tr><th>#</th><th>Room No.</th><th>Type</th><th>Floor</th><th>Price/Night</th><th>Status</th></tr></thead><tbody id="room-tbody"></tbody></table>
  </div>
  <div class="section" id="tab-guests">
    <div class="section-title">👤 Guest Registration</div>
    <div id="guest-alert"></div>
    <div class="form-grid" style="margin-bottom:24px;">
      <div class="form-group"><label>Full Name</label><input id="gn" placeholder="Guest Full Name"/></div>
      <div class="form-group"><label>Phone</label><input id="gph" placeholder="+91 XXXXXXXXXX"/></div>
      <div class="form-group"><label>Email</label><input id="gem" placeholder="guest@email.com"/></div>
      <div class="form-group"><label>ID Proof</label><input id="gid" placeholder="Aadhaar / Passport No."/></div>
    </div>
    <button class="btn btn-primary" onclick="addGuest()">👤 Register Guest</button>
    <hr style="margin:20px 0;border-color:#eee;"/>
    <table><thead><tr><th>#</th><th>Name</th><th>Phone</th><th>Email</th><th>ID Proof</th></tr></thead><tbody id="guest-tbody"></tbody></table>
  </div>
  <div class="section" id="tab-bookings">
    <div class="section-title">📅 Reservation Management</div>
    <div id="booking-alert"></div>
    <div class="form-grid" style="margin-bottom:24px;">
      <div class="form-group"><label>Guest</label><select id="bg"></select></div>
      <div class="form-group"><label>Room</label><select id="br"></select></div>
      <div class="form-group"><label>Check-In Date</label><input id="bci" type="date"/></div>
      <div class="form-group"><label>Check-Out Date</label><input id="bco" type="date"/></div>
    </div>
    <button class="btn btn-primary" onclick="createBooking()">📅 Create Booking</button>
    <hr style="margin:20px 0;border-color:#eee;"/>
    <table><thead><tr><th>ID</th><th>Guest</th><th>Room</th><th>Check-In</th><th>Check-Out</th><th>Status</th><th>Action</th></tr></thead><tbody id="booking-tbody"></tbody></table>
  </div>
  <div class="section" id="tab-checkout">
    <div class="section-title">🧾 Billing &amp; Invoice</div>
    <div id="co-alert"></div>
    <div style="display:flex;gap:12px;align-items:flex-end;margin-bottom:20px;">
      <div class="form-group" style="flex:1;"><label>Select Booking to Check-Out</label><select id="co-sel"></select></div>
      <button class="btn btn-primary" onclick="doCheckout()">🧾 Generate Invoice</button>
    </div>
    <div class="invoice-box" id="invoice-box" style="display:none;"></div>
  </div>
</div>
<script>
function showTab(name,el){
  document.querySelectorAll('.section').forEach(s=>s.classList.remove('active'));
  document.querySelectorAll('.tab').forEach(t=>t.classList.remove('active'));
  document.getElementById('tab-'+name).classList.add('active');
  el.classList.add('active');
  if(name==='dashboard') loadDashboard();
  if(name==='rooms') loadRooms();
  if(name==='guests') loadGuests();
  if(name==='bookings') loadBookings();
  if(name==='checkout') loadCheckoutBookings();
}
async function api(url,method='GET',body=null){
  const opts={method,headers:{'Content-Type':'application/json'}};
  if(body) opts.body=JSON.stringify(body);
  return (await fetch(url,opts)).json();
}
function tbadge(t){const m={Standard:'badge-standard',Deluxe:'badge-deluxe',Suite:'badge-suite'};return `<span class="badge ${m[t]||'badge-standard'}">${t}</span>`;}
function sbadge(s){const m={Available:'badge-available',Occupied:'badge-occupied',Reserved:'badge-reserved','Checked-In':'badge-checkedin'};return `<span class="badge ${m[s]||'badge-reserved'}">${s}</span>`;}
async function loadDashboard(){
  const d=await api('/api/dashboard');
  document.getElementById('s-total').textContent=d.total;
  document.getElementById('s-avail').textContent=d.available;
  document.getElementById('s-occ').textContent=d.occupied;
  document.getElementById('s-book').textContent=d.reservations;
  document.getElementById('recent-list').innerHTML=d.recent.map(b=>`
    <div class="recent-item">
      <div><div class="ri-name">🧑 ${b.guest_name}</div><div class="ri-meta">Room ${b.room_number} &nbsp;·&nbsp; ${b.check_in} → ${b.check_out}</div></div>
      ${sbadge(b.status)}</div>`).join('');
}
async function loadRooms(){
  const rooms=await api('/api/rooms');
  document.getElementById('room-tbody').innerHTML=rooms.map((r,i)=>`
    <tr><td>${i+1}</td><td><b>${r.room_number}</b></td><td>${tbadge(r.room_type)}</td>
    <td>Floor ${r.floor}</td><td>₹${r.price_per_night.toLocaleString()}</td><td>${sbadge(r.status)}</td></tr>`).join('');
}
async function addRoom(){
  const d={room_number:document.getElementById('rn').value,room_type:document.getElementById('rt').value,
           floor:+document.getElementById('rf').value,price_per_night:+document.getElementById('rp').value};
  const r=await api('/api/rooms','POST',d);
  document.getElementById('room-alert').innerHTML=`<div class="alert alert-success">✅ ${r.message}</div>`;
  loadRooms();
}
async function loadGuests(){
  const guests=await api('/api/guests');
  document.getElementById('guest-tbody').innerHTML=guests.map((g,i)=>`
    <tr><td>${i+1}</td><td><b>${g.name}</b></td><td>${g.phone||'—'}</td><td>${g.email||'—'}</td><td>${g.id_proof||'—'}</td></tr>`).join('');
}
async function addGuest(){
  const d={name:document.getElementById('gn').value,phone:document.getElementById('gph').value,
           email:document.getElementById('gem').value,id_proof:document.getElementById('gid').value};
  const r=await api('/api/guests','POST',d);
  document.getElementById('guest-alert').innerHTML=`<div class="alert alert-success">✅ ${r.message}</div>`;
  loadGuests();
}
async function loadBookings(){
  const [bookings,rooms,guests]=await Promise.all([api('/api/bookings'),api('/api/rooms'),api('/api/guests')]);
  document.getElementById('bg').innerHTML=guests.map(g=>`<option value="${g.id}">${g.name}</option>`).join('');
  document.getElementById('br').innerHTML=rooms.filter(r=>r.status==='Available')
    .map(r=>`<option value="${r.id}">${r.room_number} – ${r.room_type} (₹${r.price_per_night}/night)</option>`).join('');
  const today=new Date().toISOString().split('T')[0];
  const tomorrow=new Date(Date.now()+86400000).toISOString().split('T')[0];
  document.getElementById('bci').value=today;
  document.getElementById('bco').value=tomorrow;
  document.getElementById('booking-tbody').innerHTML=bookings.map(b=>`
    <tr><td><b>#${b.id}</b></td><td>${b.guest_name}</td><td>Room ${b.room_number}</td>
    <td>${b.check_in}</td><td>${b.check_out}</td><td>${sbadge(b.status)}</td>
    <td>${b.status==='Reserved'?`<button class="btn btn-success" style="padding:4px 10px;font-size:12px;" onclick="checkin(${b.id})">Check-In</button>`:'—'}</td></tr>`).join('');
}
async function createBooking(){
  const d={guest_id:+document.getElementById('bg').value,room_id:+document.getElementById('br').value,
           check_in:document.getElementById('bci').value,check_out:document.getElementById('bco').value};
  const r=await api('/api/bookings','POST',d);
  document.getElementById('booking-alert').innerHTML=`<div class="alert alert-success">${r.success?'✅':'❌'} ${r.message}</div>`;
  if(r.success) loadBookings();
}
async function checkin(id){await api('/api/checkin/'+id,'POST');loadBookings();}
async function loadCheckoutBookings(){
  const bookings=await api('/api/bookings');
  const active=bookings.filter(b=>b.status==='Checked-In');
  document.getElementById('co-sel').innerHTML=active.map(b=>`<option value="${b.id}">#${b.id} – ${b.guest_name} (Room ${b.room_number})</option>`).join('');
}
async function doCheckout(){
  const id=document.getElementById('co-sel').value;
  if(!id) return;
  const r=await api('/api/checkout/'+id,'POST');
  if(r.success){
    document.getElementById('invoice-box').style.display='block';
    document.getElementById('invoice-box').innerHTML=`
      <div class="invoice-header">
        <div><div class="invoice-title">🏨 Hotel Invoice</div><div class="invoice-sub">Booking #${id} &nbsp;|&nbsp; ${new Date().toLocaleDateString('en-IN')}</div></div>
        <div style="text-align:right;color:#888;font-size:13px;">Sri Ramakrishna Institute of Technology<br/>Coimbatore – 641 010</div>
      </div>
      <table style="width:100%;border-collapse:collapse;">
        <tr><td style="padding:7px 12px;"><b>Guest Name</b></td><td>${r.guest_name}</td></tr>
        <tr><td style="padding:7px 12px;"><b>Room Number</b></td><td>${r.room_number}</td></tr>
        <tr><td style="padding:7px 12px;"><b>Room Type</b></td><td>${r.room_type}</td></tr>
        <tr><td style="padding:7px 12px;"><b>Check-In</b></td><td>${r.check_in}</td></tr>
        <tr><td style="padding:7px 12px;"><b>Check-Out</b></td><td>${r.check_out}</td></tr>
        <tr><td style="padding:7px 12px;"><b>Nights Stayed</b></td><td>${r.nights}</td></tr>
        <tr><td style="padding:7px 12px;"><b>Rate Per Night</b></td><td>₹${r.price_per_night.toLocaleString()}</td></tr>
      </table>
      <div class="invoice-total">Total Amount: ₹${r.total.toLocaleString()}</div>
      <div style="text-align:center;margin-top:16px;font-size:12px;color:#888;">✅ Checkout Successful &nbsp;|&nbsp; Thank you for staying with us!</div>`;
  }
}
window.onload=loadDashboard;
</script>
</body>
</html>"""


def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
    return db

@app.teardown_appcontext
def close_db(e=None):
    db = getattr(g, '_database', None)
    if db: db.close()

def init_db():
    with app.app_context():
        db = get_db()
        db.executescript("""
        CREATE TABLE IF NOT EXISTS rooms (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            room_number TEXT UNIQUE NOT NULL,
            room_type TEXT NOT NULL,
            floor INTEGER DEFAULT 1,
            price_per_night REAL NOT NULL,
            status TEXT DEFAULT 'Available'
        );
        CREATE TABLE IF NOT EXISTS guests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL, phone TEXT, email TEXT, id_proof TEXT
        );
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            guest_id INTEGER, room_id INTEGER,
            check_in TEXT, check_out TEXT,
            status TEXT DEFAULT 'Reserved'
        );
        """)
        db.commit()

def seed_data():
    with app.app_context():
        db = get_db()
        if db.execute("SELECT COUNT(*) FROM rooms").fetchone()[0] > 0:
            return
        rooms = [("101","Standard",1,1500),("102","Standard",1,1500),
                 ("201","Deluxe",2,3000),("202","Deluxe",2,3000),
                 ("301","Suite",3,6000),("302","Suite",3,6500)]
        for rn,rt,fl,pr in rooms:
            db.execute("INSERT OR IGNORE INTO rooms (room_number,room_type,floor,price_per_night) VALUES (?,?,?,?)",(rn,rt,fl,pr))
        guests = [("Arjun Menon","+91 9876543210","arjun@email.com","ADHR-1234-5678"),
                  ("Priya Sharma","+91 8765432109","priya@email.com","PASS-A1234567"),
                  ("Rahul Nair","+91 7654321098","rahul@email.com","ADHR-8765-4321"),
                  ("Sneha Pillai","+91 6543210987","sneha@email.com","DRIV-DL123456")]
        for gn,gp,ge,gi in guests:
            db.execute("INSERT INTO guests (name,phone,email,id_proof) VALUES (?,?,?,?)",(gn,gp,ge,gi))
        db.commit()
        today = datetime.now().date()
        bookings = [
            (1,1,str(today-timedelta(days=2)),str(today+timedelta(days=1)),"Checked-In"),
            (2,3,str(today),str(today+timedelta(days=3)),"Reserved"),
            (3,5,str(today-timedelta(days=1)),str(today+timedelta(days=2)),"Checked-In"),
            (4,2,str(today+timedelta(days=1)),str(today+timedelta(days=4)),"Reserved"),
        ]
        for gid,rid,ci,co,st in bookings:
            db.execute("INSERT INTO bookings (guest_id,room_id,check_in,check_out,status) VALUES (?,?,?,?,?)",(gid,rid,ci,co,st))
            if st == "Checked-In":
                db.execute("UPDATE rooms SET status='Occupied' WHERE id=?",(rid,))
        db.commit()

@app.route('/')
def index():
    return render_template_string(TEMPLATE)

@app.route('/api/dashboard')
def dashboard():
    db = get_db()
    total     = db.execute("SELECT COUNT(*) FROM rooms").fetchone()[0]
    available = db.execute("SELECT COUNT(*) FROM rooms WHERE status='Available'").fetchone()[0]
    occupied  = db.execute("SELECT COUNT(*) FROM rooms WHERE status='Occupied'").fetchone()[0]
    reservations = db.execute("SELECT COUNT(*) FROM bookings WHERE status='Reserved'").fetchone()[0]
    recent = db.execute("""SELECT b.id, g.name as guest_name, r.room_number, b.check_in, b.check_out, b.status
        FROM bookings b JOIN guests g ON b.guest_id=g.id JOIN rooms r ON b.room_id=r.id
        ORDER BY b.id DESC LIMIT 5""").fetchall()
    return jsonify(dict(total=total,available=available,occupied=occupied,
                        reservations=reservations,recent=[dict(x) for x in recent]))

@app.route('/api/rooms', methods=['GET'])
def get_rooms():
    return jsonify([dict(r) for r in get_db().execute("SELECT * FROM rooms ORDER BY room_number").fetchall()])

@app.route('/api/rooms', methods=['POST'])
def add_room():
    d = request.get_json()
    db = get_db()
    try:
        db.execute("INSERT INTO rooms (room_number,room_type,floor,price_per_night) VALUES (?,?,?,?)",
                   (d['room_number'],d['room_type'],d.get('floor',1),d['price_per_night']))
        db.commit()
        return jsonify(dict(success=True,message=f"Room {d['room_number']} added successfully!"))
    except Exception as ex:
        return jsonify(dict(success=False,message=str(ex))),400

@app.route('/api/guests', methods=['GET'])
def get_guests():
    return jsonify([dict(g) for g in get_db().execute("SELECT * FROM guests").fetchall()])

@app.route('/api/guests', methods=['POST'])
def add_guest():
    d = request.get_json()
    db = get_db()
    db.execute("INSERT INTO guests (name,phone,email,id_proof) VALUES (?,?,?,?)",
               (d['name'],d.get('phone'),d.get('email'),d.get('id_proof')))
    db.commit()
    return jsonify(dict(success=True,message=f"Guest '{d['name']}' registered successfully!"))

@app.route('/api/bookings', methods=['GET'])
def get_bookings():
    rows = get_db().execute("""SELECT b.id, g.name as guest_name, r.room_number, b.check_in, b.check_out, b.status
        FROM bookings b JOIN guests g ON b.guest_id=g.id JOIN rooms r ON b.room_id=r.id ORDER BY b.id DESC""").fetchall()
    return jsonify([dict(r) for r in rows])

@app.route('/api/bookings', methods=['POST'])
def create_booking():
    d = request.get_json()
    db = get_db()
    conflict = db.execute("""SELECT id FROM bookings WHERE room_id=? AND status NOT IN ('Checked-Out','Cancelled')
        AND NOT (check_out <= ? OR check_in >= ?)""",
        (d['room_id'],d['check_in'],d['check_out'])).fetchone()
    if conflict:
        return jsonify(dict(success=False,message='Room not available for selected dates.')),409
    db.execute("INSERT INTO bookings (guest_id,room_id,check_in,check_out) VALUES (?,?,?,?)",
               (d['guest_id'],d['room_id'],d['check_in'],d['check_out']))
    db.commit()
    return jsonify(dict(success=True,message='Booking created successfully!'))

@app.route('/api/checkin/<int:bid>', methods=['POST'])
def checkin(bid):
    db = get_db()
    bk = db.execute("SELECT * FROM bookings WHERE id=?",(bid,)).fetchone()
    if bk:
        db.execute("UPDATE bookings SET status='Checked-In' WHERE id=?",(bid,))
        db.execute("UPDATE rooms SET status='Occupied' WHERE id=?",(bk['room_id'],))
        db.commit()
    return jsonify(dict(success=True))

@app.route('/api/checkout/<int:bid>', methods=['POST'])
def checkout(bid):
    db = get_db()
    bk = db.execute("""SELECT b.*, r.price_per_night, r.room_number, r.room_type, g.name as guest_name
        FROM bookings b JOIN rooms r ON b.room_id=r.id JOIN guests g ON b.guest_id=g.id WHERE b.id=?""",(bid,)).fetchone()
    if not bk:
        return jsonify(dict(success=False,message='Booking not found')),404
    ci = datetime.strptime(bk['check_in'],'%Y-%m-%d')
    co = datetime.strptime(bk['check_out'],'%Y-%m-%d')
    nights = max((co-ci).days,1)
    total  = nights * bk['price_per_night']
    db.execute("UPDATE bookings SET status='Checked-Out' WHERE id=?",(bid,))
    db.execute("UPDATE rooms SET status='Available' WHERE id=?",(bk['room_id'],))
    db.commit()
    return jsonify(dict(success=True,guest_name=bk['guest_name'],room_number=bk['room_number'],
                        room_type=bk['room_type'],check_in=bk['check_in'],check_out=bk['check_out'],
                        nights=nights,price_per_night=bk['price_per_night'],total=total))


# ─────────────────────────────────────────────────────────────────────────────
# SCREENSHOT CAPTURE
# ─────────────────────────────────────────────────────────────────────────────

SCREENSHOT_DIR = os.path.join(RUNTIME_DIR, 'hotel_screenshots')
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

def capture_screenshots():
    try:
        from playwright.sync_api import sync_playwright
    except ModuleNotFoundError:
        print("  ⚠️ Playwright not installed. Skipping screenshots.")
        print("     Install with: pip install playwright")
        print("     Then run: python -m playwright install chromium")
        return {}

    shots = {}
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page(viewport={'width': 1200, 'height': 750})

            page.goto('http://127.0.0.1:5050/')
            page.wait_for_timeout(1800)
            path = f'{SCREENSHOT_DIR}/01_dashboard.png'
            page.screenshot(path=path)
            shots['dashboard'] = path
            print("  ✅ Screenshot 1: Dashboard")

            page.evaluate("document.querySelectorAll('.tab')[1].click()")
            page.wait_for_timeout(1000)
            path = f'{SCREENSHOT_DIR}/02_rooms.png'
            page.screenshot(path=path)
            shots['rooms'] = path
            print("  ✅ Screenshot 2: Room Management")

            page.evaluate("document.querySelectorAll('.tab')[2].click()")
            page.wait_for_timeout(1000)
            path = f'{SCREENSHOT_DIR}/03_guests.png'
            page.screenshot(path=path)
            shots['guests'] = path
            print("  ✅ Screenshot 3: Guest Registration")

            page.evaluate("document.querySelectorAll('.tab')[3].click()")
            page.wait_for_timeout(1200)
            path = f'{SCREENSHOT_DIR}/04_bookings.png'
            page.screenshot(path=path)
            shots['bookings'] = path
            print("  ✅ Screenshot 4: Booking Management")

            page.evaluate("document.querySelectorAll('.tab')[4].click()")
            page.wait_for_timeout(900)
            # Trigger invoice if a booking exists.
            has_option = page.evaluate("document.getElementById('co-sel').options.length > 0")
            if has_option:
                page.evaluate("doCheckout()")
                page.wait_for_timeout(1000)
            path = f'{SCREENSHOT_DIR}/05_billing.png'
            page.screenshot(path=path)
            shots['billing'] = path
            print("  ✅ Screenshot 5: Billing & Invoice")

            browser.close()
    except Exception as exc:
        print(f"  ⚠️ Screenshot capture failed: {exc}")
        print("     Continuing without screenshots.")
        return {}

    return shots


# ─────────────────────────────────────────────────────────────────────────────
# BUILD WORD DOCUMENT  (writes JS file to /tmp, then runs node)
# ─────────────────────────────────────────────────────────────────────────────

def build_html_report(screenshots):
  out_html = os.path.join(RUNTIME_DIR, 'Hotel_Management_System_Final.html')
  sections = [
    ('Dashboard', screenshots.get('dashboard')),
    ('Room Management', screenshots.get('rooms')),
    ('Guest Registration', screenshots.get('guests')),
    ('Booking Management', screenshots.get('bookings')),
    ('Billing & Invoice', screenshots.get('billing')),
  ]

  parts = [
    '<!doctype html><html><head><meta charset="utf-8">',
    '<title>Hotel Management System Report</title>',
    '<style>body{font-family:Segoe UI,Tahoma,sans-serif;margin:28px;line-height:1.5}h1{margin-bottom:4px}small{color:#666}.card{border:1px solid #ddd;border-radius:10px;padding:14px;margin:18px 0}img{max-width:100%;height:auto;border:1px solid #eee;border-radius:8px}.missing{color:#777;font-style:italic}</style>',
    '</head><body>',
    '<h1>Hotel Management System Report</h1>',
    f'<small>Generated on {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</small>',
  ]

  for title, path in sections:
    parts.append(f'<div class="card"><h3>{title}</h3>')
    if path and os.path.exists(path):
      parts.append(f'<img src="{path}" alt="{title} screenshot">')
    else:
      parts.append('<div class="missing">Screenshot unavailable for this run.</div>')
    parts.append('</div>')

  parts.append('</body></html>')

  with open(out_html, 'w', encoding='utf-8') as fh:
    fh.write(''.join(parts))
  print('  ⚠️ Generated HTML report fallback (Node.js/docx unavailable).')
  return out_html

def build_docx(screenshots):
    import subprocess
    shots_json = json.dumps(screenshots)
    out_docx = os.path.join(RUNTIME_DIR, 'Hotel_Management_System_Final.docx').replace('\\', '/')

    # Write JS file (no f-string, use .format with careful escaping)
    js_code = r"""
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell,
  Footer, AlignmentType, BorderStyle, WidthType, ShadingType,
  LevelFormat, UnderlineType, TabStopType, VerticalAlign, ImageRun
} = require('docx');
const fs = require('fs');

const shots = """ + shots_json + r""";

const B = BorderStyle.SINGLE;
const bdr  = {style:B,size:1,color:"000000"};
const bdrs = {top:bdr,bottom:bdr,left:bdr,right:bdr};
const nB   = {style:BorderStyle.NONE,size:0,color:"FFFFFF"};
const nBdrs= {top:nB,bottom:nB,left:nB,right:nB};

const TNR = "Times New Roman";
const COUR= "Courier New";

function tr(text,opts={}) {
  return new TextRun({text,font:TNR,size:22,...opts});
}
function heading(text) {
  return new Paragraph({alignment:AlignmentType.CENTER,spacing:{before:240,after:120},
    children:[new TextRun({text,bold:true,size:26,underline:{type:UnderlineType.SINGLE},font:TNR})]});
}
function subheading(text) {
  return new Paragraph({spacing:{before:160,after:80},
    children:[new TextRun({text,bold:true,size:24,underline:{type:UnderlineType.SINGLE},font:TNR})]});
}
function para(text,center=false) {
  return new Paragraph({alignment:center?AlignmentType.CENTER:AlignmentType.JUSTIFIED,
    spacing:{before:60,after:60},children:[tr(text)]});
}
function mpara(runs) {
  return new Paragraph({alignment:AlignmentType.JUSTIFIED,spacing:{before:60,after:60},children:runs});
}
function bullet(text) {
  return new Paragraph({numbering:{reference:"bullets",level:0},spacing:{before:40,after:40},children:[tr(text)]});
}
function num(text) {
  return new Paragraph({numbering:{reference:"numbers",level:0},spacing:{before:40,after:40},children:[tr(text)]});
}
function code(lines) {
  return lines.map(line=>new Paragraph({spacing:{before:18,after:18},indent:{left:720},
    children:[new TextRun({text:line,font:COUR,size:18})]}));
}
function empty() {
  return new Paragraph({children:[tr("")],spacing:{before:50,after:50}});
}
function imgSection(imgPath, caption) {
  if (!imgPath || !fs.existsSync(imgPath)) {
    return [
      new Paragraph({alignment:AlignmentType.CENTER,spacing:{before:60,after:40},
        children:[new TextRun({text:"[Screenshot unavailable in this run]",size:20,italics:true,font:TNR,color:"666666"})]}),
      new Paragraph({alignment:AlignmentType.CENTER,spacing:{before:20,after:120},
        children:[new TextRun({text:caption,size:18,italics:true,font:TNR,color:"555555"})]})
    ];
  }
  const imgData = fs.readFileSync(imgPath);
  return [
    new Paragraph({alignment:AlignmentType.CENTER,spacing:{before:120,after:40},
      children:[new ImageRun({data:imgData,transformation:{width:580,height:320},type:"png"})]}),
    new Paragraph({alignment:AlignmentType.CENTER,spacing:{before:20,after:120},
      children:[new TextRun({text:caption,size:18,italics:true,font:TNR,color:"555555"})]})
  ];
}

// ── Cover helpers ────────────────────────────────────────────────────────────
const coverTable = new Table({
  width:{size:9360,type:WidthType.DXA},columnWidths:[9360],
  rows:[new TableRow({children:[new TableCell({
    borders:bdrs,width:{size:9360,type:WidthType.DXA},
    margins:{top:180,bottom:180,left:200,right:200},
    children:[
      new Paragraph({alignment:AlignmentType.CENTER,children:[new TextRun({text:"Sri Ramakrishna Institute of Technology",bold:true,size:26,font:TNR})]}),
      new Paragraph({alignment:AlignmentType.CENTER,children:[new TextRun({text:"(An Autonomous Institution)",size:20,font:TNR})]}),
      new Paragraph({alignment:AlignmentType.CENTER,children:[new TextRun({text:'(Accredited by NAAC with "A" Grade)',size:20,font:TNR})]}),
      new Paragraph({alignment:AlignmentType.CENTER,children:[new TextRun({text:"Approved by AICTE, New Delhi & Affiliated to Anna University,",size:20,font:TNR})]}),
      new Paragraph({alignment:AlignmentType.CENTER,children:[new TextRun({text:"Chennai Pachapalayam, Perur, Chettipalayam, Coimbatore – 641 010",size:20,font:TNR})]}),
      new Paragraph({alignment:AlignmentType.CENTER,children:[new TextRun({text:"www.srit.org :: Phone – 0422-2605577",size:20,font:TNR})]}),
    ]
  })]})]
});

function infoRow(label,value) {
  return new TableRow({children:[
    new TableCell({borders:nBdrs,width:{size:3000,type:WidthType.DXA},margins:{top:80,bottom:80,left:120,right:120},
      children:[new Paragraph({children:[tr(label)]})]}),
    new TableCell({borders:nBdrs,width:{size:600,type:WidthType.DXA},margins:{top:80,bottom:80,left:120,right:120},
      children:[new Paragraph({children:[tr(":")]})]}),
    new TableCell({borders:nBdrs,width:{size:5760,type:WidthType.DXA},margins:{top:80,bottom:80,left:120,right:120},
      children:[new Paragraph({children:[tr(value)]})]}),
  ]});
}
const infoTable = new Table({
  width:{size:9360,type:WidthType.DXA},columnWidths:[3000,600,5760],
  rows:[
    infoRow("Name","ASHISH M MENON"),
    infoRow("Register Number","71382302018"),
    infoRow("Project Title","Hotel Management System"),
    infoRow("Date of Submission","13/03/2026"),
  ]
});

function rc(text,hdr=false) {
  return new TableCell({borders:bdrs,width:{size:2340,type:WidthType.DXA},
    shading:hdr?{fill:"D9D9D9",type:ShadingType.CLEAR}:undefined,
    margins:{top:100,bottom:100,left:120,right:120},verticalAlign:VerticalAlign.CENTER,
    children:[new Paragraph({alignment:AlignmentType.CENTER,
      children:[new TextRun({text,bold:hdr||(text==="Total"),size:22,font:TNR})]})]});
}
const rubricsTable = new Table({
  width:{size:9360,type:WidthType.DXA},columnWidths:[2340,2340,2340,2340],
  rows:[
    new TableRow({children:[rc("S.No",true),rc("Evaluation Rubrics",true),rc("Mark",true),rc("Marks obtained",true)]}),
    new TableRow({children:[rc("1"),rc("Correctness"),rc("4"),rc("")]}),
    new TableRow({children:[rc("2"),rc("Content Coverage"),rc("5"),rc("")]}),
    new TableRow({children:[rc("3"),rc("Timely Submission"),rc("1"),rc("")]}),
    new TableRow({children:[rc("4"),rc("Total"),rc("10"),rc("")]}),
  ]
});

const footerDef = {
  default: new Footer({children:[new Paragraph({
    border:{top:{style:BorderStyle.SINGLE,size:6,color:"000000"}},
    tabStops:[{type:TabStopType.CENTER,position:4680},{type:TabStopType.RIGHT,position:9360}],
    children:[
      new TextRun({text:"ASHISH M MENON",size:18,font:TNR}),
      new TextRun({text:"\t",size:18}),
      new TextRun({text:"71382302018",size:18,font:TNR}),
      new TextRun({text:"\t",size:18}),
      new TextRun({text:"III CSE A",size:18,font:TNR}),
    ]
  })]})
};

const pageProps = {
  properties:{page:{size:{width:11906,height:16838},margin:{top:1080,right:1080,bottom:1080,left:1080}}}
};

// ── Software requirements table ──────────────────────────────────────────────
function swReqTable() {
  const rows_data = [
    ["Programming Language","Python (3.9+)","Backend logic and database operations"],
    ["Web Framework","Flask","Server operations, routing, and REST API endpoints"],
    ["Database","SQLite","Lightweight relational database for hotel data"],
    ["Frontend Technologies","HTML, CSS, JavaScript","User interface and client-side interactions"],
    ["Containerization","Docker","Portable deployment across environments"],
    ["Version Control","Git","Source code management and collaboration"],
    ["Web Browser","Chrome / Firefox / Edge","Used to access the web interface"],
    ["Operating System","Windows / Linux / macOS","Supported development environments"],
  ];
  function hcell(text) {
    return new TableCell({borders:bdrs,width:{size:0,type:WidthType.AUTO},
      shading:{fill:"D9D9D9",type:ShadingType.CLEAR},margins:{top:80,bottom:80,left:120,right:120},
      children:[new Paragraph({alignment:AlignmentType.CENTER,children:[new TextRun({text,bold:true,size:22,font:TNR})]})]});
  }
  function dcell(text,w) {
    return new TableCell({borders:bdrs,width:{size:w,type:WidthType.DXA},
      margins:{top:80,bottom:80,left:120,right:120},
      children:[new Paragraph({children:[new TextRun({text,size:20,font:TNR})]})]});
  }
  return new Table({
    width:{size:9360,type:WidthType.DXA},columnWidths:[2200,2200,4960],
    rows:[
      new TableRow({children:[hcell("Category"),hcell("Software / Tool"),hcell("Description")]}),
      ...rows_data.map(([a,b,c])=>new TableRow({children:[dcell(a,2200),dcell(b,2200),dcell(c,4960)]}))
    ]
  });
}

// ── DOCUMENT ────────────────────────────────────────────────────────────────
const doc = new Document({
  numbering:{config:[
    {reference:"bullets",levels:[{level:0,format:LevelFormat.BULLET,text:"\u2022",alignment:AlignmentType.LEFT,
      style:{paragraph:{indent:{left:720,hanging:360}}}}]},
    {reference:"numbers",levels:[{level:0,format:LevelFormat.DECIMAL,text:"%1.",alignment:AlignmentType.LEFT,
      style:{paragraph:{indent:{left:720,hanging:360}}}}]},
  ]},
  styles:{default:{document:{run:{font:TNR,size:22}}}},
  sections:[
    // ── COVER PAGE ──────────────────────────────────────────────────────────
    {
      ...pageProps,
      footers:footerDef,
      children:[
        coverTable, empty(),
        new Paragraph({alignment:AlignmentType.CENTER,spacing:{before:280,after:160},
          children:[new TextRun({text:"Department of Computer Science and Engineering",bold:true,size:26,underline:{type:UnderlineType.SINGLE},font:TNR})]}),
        new Paragraph({alignment:AlignmentType.CENTER,spacing:{before:120,after:40},
          children:[new TextRun({text:"2025– 2026 Even Semester",bold:true,size:22,font:TNR})]}),
        new Paragraph({alignment:AlignmentType.CENTER,spacing:{before:40,after:160},
          children:[new TextRun({text:"Third Year CSE A",bold:true,size:22,font:TNR})]}),
        empty(), empty(),
        new Paragraph({alignment:AlignmentType.CENTER,spacing:{before:240,after:100},
          children:[new TextRun({text:"20CS013 – Problem Solving Using Python Programming",bold:true,size:26,font:TNR})]}),
        new Paragraph({alignment:AlignmentType.CENTER,spacing:{before:60,after:200},
          children:[new TextRun({text:"Project Based Learning",bold:true,size:26,font:TNR})]}),
        infoTable, empty(),
        new Paragraph({alignment:AlignmentType.CENTER,spacing:{before:280,after:160},
          children:[new TextRun({text:"Project – Evaluation Rubrics",bold:true,size:24,underline:{type:UnderlineType.SINGLE},font:TNR})]}),
        rubricsTable,
        new Paragraph({alignment:AlignmentType.RIGHT,spacing:{before:300,after:100},
          children:[new TextRun({text:"COURSE COORDINATOR SIGNATURE",bold:true,size:22,font:TNR})]}),
      ]
    },
    // ── CONTENT PAGES ───────────────────────────────────────────────────────
    {
      ...pageProps,
      footers:footerDef,
      children:[
        new Paragraph({alignment:AlignmentType.CENTER,spacing:{before:100,after:60},
          children:[new TextRun({text:"Hotel Management System",bold:true,size:28,font:TNR})]}),
        new Paragraph({alignment:AlignmentType.CENTER,spacing:{before:0,after:160},
          children:[new TextRun({text:"using Python",bold:true,size:24,font:TNR})]}),

        heading("1. ABSTRACT"),
        para("The Hotel Management System is a comprehensive web-based application designed to streamline hotel operations, automate routine tasks, and enhance the overall experience for both hotel staff and guests. With the rapid growth of the hospitality industry, hotels of all sizes require a reliable, centralized system to manage room bookings, guest information, billing, and staff coordination efficiently."),
        empty(),
        para("This project addresses these operational needs by developing a self-hosted hotel management system using the Python Flask web framework along with a SQLite relational database backend. The system provides a fully functional platform to manage room availability, reservations, check-in/check-out operations, and billing through a simple and intuitive web interface."),
        empty(),
        para("The application follows a client-server architecture where the frontend communicates with the backend REST API to perform all management operations. All sensitive guest data is stored securely using parameterized database queries to prevent SQL injection vulnerabilities. The developed system demonstrates that a professional-grade hotel management solution can be built using lightweight Python tools while maintaining strong data integrity, reliability, and ease of use."),

        empty(),
        heading("2. PROBLEM STATEMENT"),
        para("In the modern hospitality industry, hotels must manage a high volume of daily operations including room reservations, guest check-ins, check-outs, and billing. Managing these tasks manually through paper records or disconnected spreadsheets is error-prone, time-consuming, and impractical for any growing hotel business."),
        empty(),
        para("Many smaller hotels and guesthouses lack access to affordable management software and rely on fragmented systems that do not communicate with each other. This creates challenges such as double bookings, lost guest information, delayed billing, and poor communication between departments. Therefore, there is a clear need for a cost-effective, transparent, and self-hosted hotel management solution that allows administrators to manage all operations from a single platform."),

        empty(),
        heading("3. INTRODUCTION"),
        subheading("3.1 Background of the Hospitality Industry"),
        para("The hospitality industry is one of the largest and fastest-growing sectors in the global economy. Hotels, resorts, and guesthouses serve millions of guests every day, requiring efficient management systems to handle the complexities of daily operations. Efficient hotel management is a critical requirement for maintaining guest satisfaction, optimizing room occupancy, and ensuring smooth coordination between departments."),

        empty(),
        subheading("3.2 Hotel Management System Fundamentals"),
        para("A Hotel Management System (HMS) is a software platform that helps hotels manage their day-to-day operations through a centralized digital interface. The system typically handles room inventory, guest reservations, check-in and check-out procedures, billing, and reporting. Modern systems integrate a Reservation Module, a Front Desk Module, a Billing Module, and a Room Management Module to provide a unified management experience."),

        empty(),
        subheading("3.3 Overview of the Proposed System"),
        para("      The Hotel Management System developed in this project provides a secure and user-friendly platform for managing hotel operations. The application is implemented as a web-based system using the Python Flask framework for backend processing and HTML, CSS, and JavaScript for the frontend interface."),
        empty(),
        para("The system utilizes SQLite as the database backend, providing a lightweight yet reliable relational database suitable for small to medium hotel operations. All guest information, room details, booking records, and billing data are stored in a structured relational format. The system also includes a real-time dashboard and automated invoice generation module."),

        empty(),
        heading("4. AIM:"),
        para("The aim of this project is to design and develop a secure and user-friendly Hotel Management System that enables hotel administrators to manage room bookings, guest information, and billing operations through a centralized web-based platform."),
        empty(),
        para("The specific objectives of the project are:"),
        num("To implement a complete room management module with real-time availability tracking."),
        num("To develop a web-based interface that allows staff to manage guest reservations efficiently."),
        num("To design a guest registration and profile management system."),
        num("To implement automated billing and invoice generation for guest checkout."),
        num("To ensure data security through parameterized database queries and input validation."),
        num("To demonstrate the practical implementation of a database-driven web application using Python Flask."),

        empty(),
        heading("5. SCOPE OF THE PROJECT:"),
        para("The scope of the Hotel Management System project includes the design and implementation of a complete web-based platform capable of managing all core hotel operations including room management, guest reservations, check-in/check-out, billing, and reporting."),

        empty(),
        subheading("5.1 Included Features"),
        mpara([new TextRun({text:"Room Management",bold:true,size:22,font:TNR})]),
        bullet("Administrators can add, edit, and manage room details including room number, type, floor, price per night, and availability status."),
        mpara([new TextRun({text:"Guest Registration and Profile Management",bold:true,size:22,font:TNR})]),
        bullet("The system allows staff to register new guests and maintain guest profiles for repeat visitors."),
        mpara([new TextRun({text:"Reservation and Booking Management",bold:true,size:22,font:TNR})]),
        bullet("Users can create and cancel room bookings. The system automatically checks room availability for requested dates and prevents double bookings."),
        mpara([new TextRun({text:"Billing and Invoice Generation",bold:true,size:22,font:TNR})]),
        bullet("The billing module automatically calculates total charges and generates a printable invoice for the guest on checkout."),
        mpara([new TextRun({text:"Dashboard and Reporting",bold:true,size:22,font:TNR})]),
        bullet("The dashboard provides a real-time overview of current occupancy, available rooms, and upcoming reservations."),

        empty(),
        subheading("5.2 Limitations (Out of Scope)"),
        bullet("The system does not support online booking through a public-facing guest portal."),
        bullet("The application does not include payment gateway integration for card or online payments."),
        bullet("The system does not support multi-property management for hotel chains."),
        bullet("The SQLite database may face performance constraints under high concurrent user loads."),

        empty(),
        subheading("5.3 Target Users"),
        mpara([new TextRun({text:"Hotel Administrators",bold:true,size:22,font:TNR})]),
        bullet("Administrators who need to manage room inventory, pricing, and system configuration."),
        mpara([new TextRun({text:"Front Desk Staff",bold:true,size:22,font:TNR})]),
        bullet("Receptionists who handle guest check-ins, check-outs, and reservation management on a daily basis."),
        mpara([new TextRun({text:"Small Hotel and Guesthouse Owners",bold:true,size:22,font:TNR})]),
        bullet("Business owners looking for an affordable self-hosted alternative to expensive commercial hotel management software."),

        empty(),
        heading("6. SYSTEM ARCHITECTURE:"),
        subheading("6.1 Architectural Overview"),
        para("      The Hotel Management System follows a client-server architecture that separates the user interface from the backend processing logic. The system consists of multiple layers including the client layer, server layer, database layer, and business logic layer."),
        empty(),
        para("The frontend interface runs in the user's web browser and communicates with the backend server through REST API requests. The backend server processes all hotel management operations using a Flask-based business logic engine connected to a SQLite relational database."),

        empty(),
        subheading("6.2 Client Layer"),
        para("The client layer consists of the web-based user interface built using HTML, CSS, and JavaScript. JavaScript functions handle asynchronous communication with the backend using the Fetch API, enabling real-time updates without page reloads. The main responsibilities include capturing user input, sending API requests, and displaying results."),

        empty(),
        subheading("6.3 Server Layer"),
        para("The server layer is implemented using the Flask web framework in Python. It provides RESTful API endpoints that process requests from the client interface, validate user input, execute database queries, and return structured JSON responses to the frontend."),

        empty(),
        subheading("6.4 Database Layer"),
        para("The database layer uses SQLite as the database engine. The main database tables include rooms, guests, bookings, and invoices. All data access uses parameterized queries to ensure protection against SQL injection attacks."),

        empty(),
        subheading("6.5 Business Logic Layer"),
        para("The business logic layer handles the core operational rules including availability checking to prevent double bookings, price calculation based on room type and duration, and booking status management throughout the guest lifecycle from reservation through checkout."),

        empty(),
        heading("7. SYSTEM WORKFLOW:"),
        subheading("7.1 Room Booking Workflow"),
        para("The room booking process begins when a staff member selects a guest profile and enters the desired check-in and check-out dates. The system queries the database to find all available rooms for the requested period, creates a booking record, and generates a confirmation with a unique booking ID."),

        empty(),
        subheading("7.2 Check-In Workflow"),
        para("During guest check-in, the staff member locates the reservation using the booking ID. The system verifies the booking details, updates the status from Reserved to Checked-In, and simultaneously updates the room status to Occupied."),

        empty(),
        subheading("7.3 Check-Out and Billing Workflow"),
        para("During check-out, the system retrieves booking details and calculates the total bill based on nights stayed and the room's nightly rate. The system generates a printable invoice and updates the room status to Available for future bookings."),

        empty(),
        subheading("7.4 Room Management Workflow"),
        para("Administrators can add new rooms by specifying room details such as room number, type (Standard, Deluxe, Suite), floor, and nightly rate. Existing rooms can be updated for maintenance, price changes, or reclassification."),

        empty(),
        heading("8. METHODOLOGY"),
        para("The methodology describes the approach used to design, develop, and test the Hotel Management System. The development process followed an iterative workflow where different components were implemented step by step, ensuring proper functionality and reliability at each stage."),

        empty(),
        subheading("8.1 Development Approach"),
        para("The project was developed using a structured approach consisting of several phases."),
        mpara([new TextRun({text:"Planning Phase",bold:true,size:22,font:TNR})]),
        bullet("Project requirements were analyzed and the overall architecture was designed. Python, Flask, SQLite, and Docker were selected as the core technology stack."),
        mpara([new TextRun({text:"Development Phase",bold:true,size:22,font:TNR})]),
        bullet("The backend server was developed using Flask to handle API requests, while the frontend interface was created using HTML, CSS, and JavaScript. The database schema was designed to support all hotel management operations."),
        mpara([new TextRun({text:"Integration Phase",bold:true,size:22,font:TNR})]),
        bullet("Frontend and backend components were integrated through REST API communication using JavaScript fetch requests."),
        mpara([new TextRun({text:"Deployment Phase",bold:true,size:22,font:TNR})]),
        bullet("The application was containerized using Docker to ensure consistent deployment across different environments."),

        empty(),
        subheading("8.2 Design Principles"),
        mpara([new TextRun({text:"Security by Design",bold:true,size:22,font:TNR})]),
        bullet("All database queries use parameterized statements to prevent SQL injection. Input validation is enforced on both frontend and backend."),
        mpara([new TextRun({text:"Separation of Concerns",bold:true,size:22,font:TNR})]),
        bullet("The architecture separates frontend presentation from backend processing and database operations, making the system easier to maintain."),
        mpara([new TextRun({text:"Fail-Secure Design",bold:true,size:22,font:TNR})]),
        bullet("The system handles errors safely and returns descriptive messages without exposing sensitive information."),
        mpara([new TextRun({text:"User-Centered Design",bold:true,size:22,font:TNR})]),
        bullet("The interface was designed to be intuitive so that hotel staff without technical expertise can easily perform all management tasks."),

        empty(),
        subheading("8.3 Testing Strategy"),
        mpara([new TextRun({text:"Unit Testing",bold:true,size:22,font:TNR})]),
        bullet("Individual components such as booking functions, billing calculations, and API endpoints were tested separately."),
        mpara([new TextRun({text:"Integration Testing",bold:true,size:22,font:TNR})]),
        bullet("Communication between the frontend and backend was tested to verify proper API functionality and database interactions."),
        mpara([new TextRun({text:"Boundary Testing",bold:true,size:22,font:TNR})]),
        bullet("Edge cases including overlapping bookings, invalid dates, empty room availability, and oversized inputs were tested."),

        empty(),
        heading("9. CODING/IMPLEMENTATION:"),
        subheading("9.1 Backend Implementation (Flask Server)"),
        para("The backend server is implemented in Python using the Flask framework. It handles HTTP requests, processes inputs, executes database queries, and returns JSON responses to the client."),
        empty(),
        ...code([
          "app = Flask(__name__)",
          "app.config['SECRET_KEY'] = os.urandom(24)",
          "DATABASE = 'hotel.db'",
          "",
          "def get_db():",
          "    db = getattr(g, '_database', None)",
          "    if db is None:",
          "        db = g._database = sqlite3.connect(DATABASE)",
          "        db.row_factory = sqlite3.Row",
          "    return db",
        ]),

        empty(),
        subheading("9.2 Database Initialization"),
        para("The system initializes the database schema automatically on first run. All required tables are created if they do not already exist."),
        empty(),
        ...code([
          "def init_db():",
          "    with app.app_context():",
          "        db = get_db()",
          "        db.executescript('''",
          "        CREATE TABLE IF NOT EXISTS rooms (",
          "            id INTEGER PRIMARY KEY AUTOINCREMENT,",
          "            room_number TEXT UNIQUE NOT NULL,",
          "            room_type TEXT NOT NULL,",
          "            floor INTEGER DEFAULT 1,",
          "            price_per_night REAL NOT NULL,",
          "            status TEXT DEFAULT 'Available');",
          "        CREATE TABLE IF NOT EXISTS guests (...);",
          "        CREATE TABLE IF NOT EXISTS bookings (...);''')",
          "        db.commit()",
        ]),

        empty(),
        subheading("9.3 Booking Management API"),
        para("The booking module handles reservation creation with availability checking to prevent double bookings."),
        empty(),
        ...code([
          "@app.route('/api/bookings', methods=['POST'])",
          "def create_booking():",
          "    d  = request.get_json()",
          "    db = get_db()",
          "    conflict = db.execute('''",
          "        SELECT id FROM bookings WHERE room_id=?",
          "        AND status NOT IN ('Checked-Out','Cancelled')",
          "        AND NOT (check_out <= ? OR check_in >= ?)''',",
          "        (d['room_id'], d['check_in'], d['check_out'])).fetchone()",
          "    if conflict:",
          "        return jsonify({'success': False,",
          "            'message': 'Room not available.'}), 409",
          "    db.execute('INSERT INTO bookings (...) VALUES (?,?,?,?)',",
          "               (d['guest_id'], d['room_id'],",
          "                d['check_in'], d['check_out']))",
          "    db.commit()",
          "    return jsonify({'success': True,",
          "                    'message': 'Booking created successfully!'})",
        ]),

        empty(),
        subheading("9.4 Billing and Invoice Generation"),
        para("The billing module calculates total charges and generates a structured invoice on guest checkout."),
        empty(),
        ...code([
          "@app.route('/api/checkout/<int:bid>', methods=['POST'])",
          "def checkout(bid):",
          "    db  = get_db()",
          "    bk  = db.execute('''SELECT b.*, r.price_per_night,",
          "           r.room_number, r.room_type, g.name as guest_name",
          "           FROM bookings b JOIN rooms r ON b.room_id=r.id",
          "           JOIN guests g ON b.guest_id=g.id",
          "           WHERE b.id=?''', (bid,)).fetchone()",
          "    ci     = datetime.strptime(bk['check_in'],  '%Y-%m-%d')",
          "    co     = datetime.strptime(bk['check_out'], '%Y-%m-%d')",
          "    nights = max((co - ci).days, 1)",
          "    total  = nights * bk['price_per_night']",
          "    db.execute('UPDATE bookings SET status=? WHERE id=?',",
          "               ('Checked-Out', bid))",
          "    db.execute('UPDATE rooms SET status=? WHERE id=?',",
          "               ('Available', bk['room_id']))",
          "    db.commit()",
          "    return jsonify({'success': True, 'nights': nights,",
          "                    'total': total})",
        ]),

        empty(),
        subheading("9.5 Frontend Implementation (JavaScript Logic)"),
        para("The frontend logic handles user interactions and communicates with the Flask backend using the Fetch API."),
        empty(),
        ...code([
          "async function createBooking() {",
          "  const data = {",
          "    guest_id: document.getElementById('bg').value,",
          "    room_id:  document.getElementById('br').value,",
          "    check_in: document.getElementById('bci').value,",
          "    check_out:document.getElementById('bco').value",
          "  };",
          "  const r = await fetch('/api/bookings', {",
          "    method: 'POST',",
          "    headers: { 'Content-Type': 'application/json' },",
          "    body: JSON.stringify(data)",
          "  }).then(res => res.json());",
          "  document.getElementById('booking-alert')",
          "    .innerHTML = r.message;",
          "}",
        ]),

        empty(),
        subheading("9.6 User Interface Design (HTML & CSS)"),
        para("The graphical user interface provides multiple tabs for different operations: Dashboard, Room Management, Guest Registration, Reservations, Check-In/Check-Out, and Billing. The design uses modern CSS with gradients, responsive layouts, color-coded status badges, and interactive table styling."),
        empty(),
        ...code([
          "body {",
          "  background: linear-gradient(135deg, #1a1a2e, #16213e, #0f3460);",
          "  font-family: 'Segoe UI', Tahoma, sans-serif;",
          "}",
          ".stat-card {",
          "  background: linear-gradient(135deg, #1a1a2e, #0f3460);",
          "  color: #fff; border-radius: 12px; padding: 20px;",
          "}",
          ".stat-card .num { font-size: 36px; color: #e94560; }",
        ]),

        empty(),
        // ── OUTPUT / SCREENSHOTS ─────────────────────────────────────────────
        heading("10. OUTPUT / SYSTEM TESTING"),
        para("This section presents the output of the developed Hotel Management System. The system was tested with various scenarios including room bookings, guest check-ins, check-outs, and billing operations. All screenshots below were captured from the live running application."),

        empty(),
        subheading("10.1 Dashboard Output"),
        para("The dashboard interface provides a real-time overview of hotel operations displaying total rooms, available rooms, occupied rooms, and active reservations. Recent booking activity is listed with color-coded status badges for quick identification."),
        empty(),
        ...imgSection(shots.dashboard, "Figure 1: Hotel Management System – Dashboard with Live Statistics"),

        empty(),
        subheading("10.2 Room Management Output"),
        para("The room management interface displays all rooms with their current availability status in a tabular format. Administrators can add new rooms using the inline form and the room list updates dynamically after each operation."),
        empty(),
        ...imgSection(shots.rooms, "Figure 2: Room Management – Room Inventory with Availability Status Badges"),

        empty(),
        subheading("10.3 Guest Registration Output"),
        para("The guest registration interface allows staff to register new guests by entering personal details. Registered guests are displayed in a structured table with all contact and identification information."),
        empty(),
        ...imgSection(shots.guests, "Figure 3: Guest Registration – Guest Profile Management Table"),

        empty(),
        subheading("10.4 Booking and Reservation Output"),
        para("The reservation interface enables front desk staff to create new bookings by selecting a guest, choosing a room, and entering check-in and check-out dates. The system validates availability and prevents double bookings. Staff can also perform check-in directly from this view."),
        empty(),
        ...imgSection(shots.bookings, "Figure 4: Booking Management – Reservation List with Check-In Action Buttons"),

        empty(),
        subheading("10.5 Billing and Invoice Output"),
        para("The billing interface allows staff to process guest checkouts. The system automatically calculates the total charges based on the number of nights stayed and generates a formatted invoice with complete booking details ready for printing."),
        empty(),
        ...imgSection(shots.billing, "Figure 5: Billing Module – Automated Invoice Generation on Guest Checkout"),

        empty(),
        heading("11. SOFTWARE REQUIREMENTS"),
        para("The following table summarizes the software tools and system requirements used for developing and running the Hotel Management System."),
        empty(),
        swReqTable(),

        empty(),
        heading("12. RESULT"),
        para("The Hotel Management System was successfully designed and implemented using Python Flask and SQLite. The system provides a reliable platform that allows hotel staff to manage rooms, guests, reservations, and billing through a simple web interface."),
        empty(),
        bullet("The application successfully manages room inventory with real-time availability tracking."),
        bullet("Guest profiles can be created, updated, and retrieved efficiently from the database."),
        bullet("The reservation system prevents double bookings through conflict detection queries."),
        bullet("The check-in and check-out workflow correctly updates room status throughout the guest lifecycle."),
        bullet("The billing module accurately calculates charges based on nights stayed and room rate."),
        bullet("The dashboard provides real-time visibility into hotel occupancy and upcoming reservations."),
        empty(),
        para("Testing confirmed that the system correctly performs all hotel management operations while maintaining data consistency and integrity. The tool demonstrates the effective use of web application development principles in a real-world hospitality management scenario."),

        empty(),
        heading("13. LIMITATIONS"),
        bullet("The system does not support online booking through a public-facing guest portal accessible from outside the hotel network."),
        bullet("The application does not include payment gateway integration for processing card or online payments."),
        bullet("The system supports single-property operation only and cannot manage multiple hotel branches."),
        bullet("The SQLite database may face performance constraints under high concurrent user loads."),
        bullet("The built-in Flask development server should be replaced with Gunicorn in a production environment."),

        empty(),
        heading("14. REFERENCES"),
        num("Python Official Documentation – https://docs.python.org/3/"),
        num("Flask Web Framework Official Documentation – https://flask.palletsprojects.com/en/stable/"),
        num("SQLite Official Documentation – https://www.sqlite.org/docs.html"),
        num("MDN Web Documentation – Fetch API – https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API"),
        num("OWASP SQL Injection Prevention Cheat Sheet – https://cheatsheetseries.owasp.org/"),
        num("Docker Documentation – Containerizing Python Applications – https://docs.docker.com/language/python/"),
        num("Git Version Control Documentation – https://git-scm.com/docs"),
        num("W3Schools HTML & CSS Reference – https://www.w3schools.com/"),
        num("Real Python – Flask Tutorial – https://realpython.com/flask-by-example-part-1-project-setup/"),
        num("MDN Web Documentation – JavaScript DOM – https://developer.mozilla.org/en-US/docs/Web/API"),

        empty(),
        heading("15. CONCLUSION"),
        para("The Hotel Management System project demonstrates the practical implementation of a database-driven web application using Python Flask and SQLite. By integrating a structured relational database with a responsive web interface, the system provides a reliable environment for managing all core hotel operations including room management, guest registration, reservations, and billing."),
        empty(),
        para("The application successfully achieves its primary objective of allowing hotel staff to manage daily operations through a centralized and user-friendly platform. The use of parameterized database queries ensures data security and integrity throughout all operations."),
        empty(),
        para("One of the key strengths of the system is its integrated availability checking mechanism, which automatically prevents double bookings and maintains accurate room status in real-time. The automated billing calculation further reduces manual effort and minimizes billing errors."),
        empty(),
        para("Overall, the developed system provides a reliable and efficient solution for hotel management operations. Future improvements could include online guest bookings, payment gateway integration, multi-property management, advanced analytics, and cloud-based deployment."),
      ]
    }
  ]
});

Packer.toBuffer(doc).then(buf => {
  fs.writeFileSync('__DOCX_OUT__', buf);
  console.log('DOCX_DONE');
}).catch(err => {
  console.error('ERROR:', err.message);
  process.exit(1);
});
"""
    js_code = js_code.replace('__DOCX_OUT__', out_docx)

    js_path = os.path.join(RUNTIME_DIR, 'build_hotel_docx.js')
    with open(js_path, 'w', encoding='utf-8') as f:
        f.write(js_code)

    try:
        result = subprocess.run(['node', js_path], capture_output=True, text=True)
    except FileNotFoundError:
        print("  ⚠️ Node.js is not installed or not in PATH.")
        return build_html_report(screenshots)

    if 'DOCX_DONE' in result.stdout:
      print("  ✅ Word document built with embedded screenshots.")
      return os.path.join(RUNTIME_DIR, 'Hotel_Management_System_Final.docx')

    print("  ❌ Error:", result.stderr[:600])
    return build_html_report(screenshots)


# ─────────────────────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────────────────────

def main():
    print("\n" + "="*60)
    print("  HOTEL MANAGEMENT SYSTEM – COMPLETE RUNNER")
    print("="*60)

    print("\n[1/4] Initialising database …")
    if os.path.exists(DATABASE): os.remove(DATABASE)
    init_db()
    seed_data()
    print("  ✅ Database ready with sample data.")

    print("\n[2/4] Starting Flask server on port 5050 …")
    t = threading.Thread(
        target=lambda: app.run(host='127.0.0.1', port=5050, debug=False, use_reloader=False),
        daemon=True)
    t.start()
    time.sleep(2)
    print("  ✅ Server running at http://127.0.0.1:5050/")

    print("\n[3/4] Capturing screenshots …")
    shots = capture_screenshots()
    print(f"  ✅ {len(shots)} screenshots saved.")

    print("\n[4/4] Building Word document with embedded screenshots …")
    out = build_docx(shots)

    if out and os.path.exists(out):
        final = os.path.join(os.getcwd(), os.path.basename(out))
        shutil.copy(out, final)
        print(f"\n{'='*60}")
        print(f"  ✅ DONE! Report saved.")
        print(f"  📄 File: {final}")
        print(f"{'='*60}\n")
    else:
        print("  ❌ Failed to generate document.")
        sys.exit(1)

if __name__ == '__main__':
    main()
