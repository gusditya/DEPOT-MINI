from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = 'kunci_rahasia_depot' # Diperlukan untuk session

# Data Menu (Database Sederhana)
MENUS = {
    1: {"nama": "PAKET A", "isi": "Ayam + Nasi + Minum", "harga": 25000},
    2: {"nama": "PAKET B", "isi": "Ayam + Nasi + Minum + Kentang", "harga": 30000},
    3: {"nama": "PAKET C", "isi": "Ayam + Nasi + Minum + Kentang + Sempol", "harga": 40000}
}

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        password = request.form['password']
        if password == "SMK":
            session['logged_in'] = True
            return redirect(url_for('menu'))
        else:
            flash('Password Salah! Silakan coba lagi.', 'danger')
    return render_template('login.html')

@app.route('/menu', methods=['GET', 'POST'])
def menu():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        # Mengambil data dari form frontend
        pilihan = int(request.form['pilihan'])
        jumlah = int(request.form['jumlah'])
        
        # Logika Perhitungan (Backend)
        item = MENUS.get(pilihan)
        if item:
            total_harga = item['harga'] * jumlah
            # Simpan data ke session untuk halaman pembayaran
            session['order'] = {
                'menu': item['nama'],
                'isi': item['isi'],
                'harga_satuan': item['harga'],
                'jumlah': jumlah,
                'total_harga': total_harga
            }
            return redirect(url_for('payment'))
            
    return render_template('menu.html', menus=MENUS)

@app.route('/payment', methods=['GET', 'POST'])
def payment():
    if not session.get('order'):
        return redirect(url_for('menu'))
    
    order_data = session['order']
    
    if request.method == 'POST':
        uang_bayar = int(request.form['bayar'])
        total_harga = order_data['total_harga']
        
        if uang_bayar < total_harga:
            flash('Uang tidak cukup!', 'danger')
        else:
            kembalian = uang_bayar - total_harga
            return render_template('receipt.html', order=order_data, bayar=uang_bayar, kembalian=kembalian)
            
    return render_template('payment.html', order=order_data)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)