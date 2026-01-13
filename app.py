from flask import Flask, render_template, request
import math

app = Flask(__name__)

def calculate_mm2_queue(lambda_rate, mu_rate, servers=2):
    """
    Menghitung parameter sistem antrian M/M/2
    lambda_rate: laju kedatangan (pelanggan/menit)
    mu_rate: laju pelayanan per server (pelanggan/menit)
    servers: jumlah server (default 2 untuk M/M/2)
    """
    # Intensitas lalu lintas per server
    rho = lambda_rate / (servers * mu_rate)
    
    # Validasi stabilitas sistem
    if rho >= 1:
        raise ValueError("Sistem tidak stabil! Laju kedatangan terlalu tinggi.")
    
    # Hitung P0 (probabilitas tidak ada pelanggan dalam sistem)
    sum_p0 = 0
    for n in range(servers):
        sum_p0 += (lambda_rate / mu_rate) ** n / math.factorial(n)
    
    # Term kedua dari P0
    p0_term2 = ((lambda_rate / mu_rate) ** servers) / (math.factorial(servers) * (1 - rho))
    p0 = 1 / (sum_p0 + p0_term2)
     
    # Jumlah rata-rata pelanggan dalam antrian (Lq)
    lq = (p0 * (lambda_rate / mu_rate) ** servers * rho) / (math.factorial(servers) * (1 - rho) ** 2)
    
    # Jumlah rata-rata pelanggan dalam sistem (L)
    l = lq + (lambda_rate / mu_rate)
    
    # Waktu rata-rata dalam antrian (Wq)
    wq = lq / lambda_rate
    
    # Waktu rata-rata dalam sistem (W)
    w = l / lambda_rate
    
    return {
        'rho': rho,
        'p0': p0,
        'L': l,
        'Lq': lq,
        'W': w,
        'Wq': wq
    }

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        try:
            # Ambil input dari user
            waktu_kedatangan = float(request.form["kedatangan"])
            waktu_pelayanan = float(request.form["pelayanan"])

            # Validasi input
            if waktu_kedatangan <= 0 or waktu_pelayanan <= 0:
                return render_template("index.html", error="Input harus bernilai positif")

            # Konversi ke laju (rate)
            lambda_kedatangan = 1 / waktu_kedatangan
            mu_pelayanan = 1 / waktu_pelayanan

            # Hitung parameter antrian M/M/2
            results = calculate_mm2_queue(lambda_kedatangan, mu_pelayanan)

            return render_template(
                "result.html",
                lambda_kedatangan=lambda_kedatangan,
                mu_pelayanan=mu_pelayanan,
                rho=results['rho'],
                L=results['L'],
                Lq=results['Lq'],
                W=results['W'],
                Wq=results['Wq'],
                P0=results['p0']
            )

        except ValueError as e:
            return render_template("index.html", error=str(e))
        except KeyError:
            return render_template("index.html", error="Semua field harus diisi")
        except (ValueError, ZeroDivisionError) as e:
            return render_template("index.html", error="Input tidak valid atau terjadi kesalahan perhitungan")

    return render_template("index.html")

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
