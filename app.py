from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def get_my_ip():
    # Ambil IP pengunjung
    ip_address = request.environ.get('HTTP_X_FORWARDED_FOR', request.remote_addr)
    
    # Tampilkan di browser
    return f"""
    <h2>IP Publik Anda Saat Ini:</h2>
    <h1>{ip_address}</h1>
    <p>Anda mengakses dari: {request.user_agent}</p>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)