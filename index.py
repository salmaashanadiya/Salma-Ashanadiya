from flask import Flask, render_template, request, redirect, make_response, send_file
from io import BytesIO
from fpdf import FPDF
import mysql.connector



app = Flask(__name__, template_folder='templates')

# Koneksi database
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'db_salma_erapot'
}

def get_db_connection():
    return mysql.connector.connect(**db_config)

def generate_salma_id_nilai():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT salma_id_nilai FROM tbsalma_nilai ORDER BY salma_id_nilai DESC LIMIT 1")
    last_id = cursor.fetchone()

    if last_id:
        if 'salma_id_nilai' in last_id and last_id['salma_id_nilai'].startswith("NP"):
            try:
                nomor = int(last_id['salma_id_nilai'][2:]) + 1
            except ValueError:
                nomor = 1
        else:
            nomor = 1
    else:
        nomor = 1

    return f"NP{nomor:03d}"


# ROUTE UTAMA: TAMPILKAN DATA SISWA
@app.route('/', methods=['GET'])
def index():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT 
            n.salma_id_nilai,
            s.salma_nis,
            s.salma_nama,
            k.salma_nama_kelas,
            m.salma_nama_mapel,
            n.salma_nilai_pengetahuan,
            n.salma_nilai_keterampilan,
            (n.salma_nilai_pengetahuan + n.salma_nilai_keterampilan)/2 AS salma_nilai_akhir,
            n.salma_semester,
            n.salma_tahun_ajaran,
            n.salma_keterangan
        FROM tbsalma_nilai n
        JOIN tbsalma_siswa s ON n.salma_nis = s.salma_nis
        JOIN tbsalma_kelas k ON s.salma_id_kelas = k.salma_id_kelas
        JOIN tbsalma_mapel m ON n.salma_id_mapel = m.salma_id_mapel
    """)
    siswa = cursor.fetchall()

    cursor.execute("SELECT salma_nis, salma_nama FROM tbsalma_siswa")
    list_siswa = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "Koneksi_Salma.html",
        siswa=siswa,
        list_siswa=list_siswa
    )


@app.route('/data', methods=['POST'])
def data_siswa():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    nis = request.form.get('nis')
    semester = request.form.get('semester')
    tahun = request.form.get('tahun')

    sql = """
        SELECT 
            n.salma_id_nilai,
            s.salma_nis,
            s.salma_nama,
            k.salma_nama_kelas,
            m.salma_nama_mapel,
            n.salma_nilai_pengetahuan,
            n.salma_nilai_keterampilan,
            (n.salma_nilai_pengetahuan + n.salma_nilai_keterampilan)/2 AS salma_nilai_akhir,
            n.salma_semester,
            n.salma_tahun_ajaran,
            n.salma_keterangan
        FROM tbsalma_nilai n
        JOIN tbsalma_siswa s ON n.salma_nis = s.salma_nis
        JOIN tbsalma_kelas k ON s.salma_id_kelas = k.salma_id_kelas
        JOIN tbsalma_mapel m ON n.salma_id_mapel = m.salma_id_mapel
        WHERE 1=1
    """
    params = []

    if nis:
        sql += " AND s.salma_nis = %s"
        params.append(nis)

    if semester:
        sql += " AND n.salma_semester = %s"
        params.append(semester)

    if tahun:
        sql += " AND n.salma_tahun_ajaran = %s"
        params.append(tahun)

    cursor.execute(sql, params)
    siswa = cursor.fetchall()

    cursor.execute("SELECT salma_nis, salma_nama FROM tbsalma_siswa")
    list_siswa = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "Koneksi_Salma.html",
        siswa=siswa,
        list_siswa=list_siswa
    )


if __name__ == "__main__":
    app.run(debug=True)



# TAMBAH DATA SISWA
@app.route('/tambah', methods=['GET', 'POST'])
def tambah():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT salma_nis, salma_nama FROM tbsalma_siswa")
    siswa = cursor.fetchall()

    cursor.execute("SELECT salma_id_mapel, salma_nama_mapel FROM tbsalma_mapel")
    mapel = cursor.fetchall()

    if request.method == 'POST':
        salma_id_nilai = generate_salma_id_nilai()
        nis = request.form['salma_nis']
        mapel_id = request.form['salma_id_mapel']
        pengetahuan = request.form['salma_nilai_pengetahuan']
        keterampilan = request.form['salma_nilai_keterampilan']
        tahun = request.form['salma_tahun_ajaran']
        predikat = request.form['salma_predikat']
        semester = request.form['salma_semester']
        
        if predikat == "A":
            salma_keterangan = "Sangat Baik"
        elif predikat == "B":
            salma_keterangan ="Baik"
        elif predikat == "C":
            salma_keterangan = "Cukup"
        else:
            salma_keterangan = "Kurang"

        cursor.execute("""
                    INSERT INTO tbsalma_nilai
                    (salma_id_nilai, salma_nis, salma_id_mapel, salma_nilai_pengetahuan,
                    salma_nilai_keterampilan, salma_tahun_ajaran, salma_semester,
                    salma_predikat, salma_keterangan)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                """, (
                    salma_id_nilai,
                    nis,
                    mapel_id,
                    pengetahuan,
                    keterampilan,
                    tahun,
                    semester,
                    predikat,
                    salma_keterangan
                ))


        conn.commit()
        cursor.close()
        conn.close()
        return redirect('/')

    cursor.close()
    conn.close()
    return render_template('Tambah.html', siswa=siswa, mapel=mapel)


# EDIT DATA SISWA
@app.route('/edit/<string:id>', methods=['GET', 'POST'])
def edit(id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == 'POST':
        pengetahuan = request.form['salma_nilai_pengetahuan']
        keterampilan = request.form['salma_nilai_keterampilan']
        keterangan = request.form['salma_keterangan']

        cursor.execute("""
            UPDATE tbsalma_nilai SET
                salma_nilai_pengetahuan=%s,
                salma_nilai_keterampilan=%s,
                salma_keterangan=%s
            WHERE salma_id_nilai=%s
        """, (pengetahuan, keterampilan, keterangan, id))

        conn.commit()
        cursor.close()
        conn.close()
        return redirect('/')
    
    cursor.execute("""
        SELECT n.*, s.salma_nama, m.salma_nama_mapel
        FROM tbsalma_nilai n
        INNER JOIN tbsalma_siswa s ON n.salma_nis = s.salma_nis
        INNER JOIN tbsalma_mapel m ON n.salma_id_mapel = m.salma_id_mapel
        WHERE n.salma_id_nilai=%s
    """, (id,))

    data = cursor.fetchone()
    cursor.close()
    conn.close()

    return render_template('Update.html', data=data)


# HAPUS DATA SISWA
@app.route('/hapus/<string:id>')
def hapus(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tbsalma_nilai WHERE salma_id_nilai=%s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect('/')



@app.route('/cetak/<nis>')
def cetak_rapot(nis):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)


    cursor.execute("""
        SELECT s.salma_nis, s.salma_nama, k.salma_nama_kelas,
               n.salma_semester, n.salma_tahun_ajaran
        FROM tbsalma_siswa s
        JOIN tbsalma_kelas k ON s.salma_id_kelas = k.salma_id_kelas
        JOIN tbsalma_nilai n ON s.salma_nis = n.salma_nis
        WHERE s.salma_nis = %s
        LIMIT 1
    """, (nis,))
    siswa = cursor.fetchone()

    if not siswa:
        cursor.close()
        conn.close()
        return "Data siswa tidak ditemukan", 404

    
    cursor.execute("""
        SELECT m.salma_nama_mapel,
               n.salma_nilai_pengetahuan,
               n.salma_nilai_keterampilan,
               ROUND((n.salma_nilai_pengetahuan + n.salma_nilai_keterampilan)/2,2)
               AS salma_nilai_akhir,
               n.salma_keterangan
        FROM tbsalma_nilai n
        JOIN tbsalma_mapel m ON n.salma_id_mapel = m.salma_id_mapel
        WHERE n.salma_nis = %s
    """, (nis,))
    nilai = cursor.fetchall()

    cursor.close()
    conn.close()


    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)


    pdf.set_fill_color(255, 182, 193)
    pdf.set_text_color(128, 0, 64)
    pdf.set_font("Arial", "B", 28)
    pdf.cell(0, 10, "LAPORAN HASIL BELAJAR", 0, 1, "C")
    pdf.ln(3)

    pdf.set_font("Arial", "", 10)
    pdf.cell(0, 6, "SMA NEGERI 2 Cimahi", 0, 1, "C")
    pdf.cell(0, 6, "Jalan Kamarung No.69, RT.2/RW.5, Citeureup, Cimahi Utara, Citeureup, Kec. Cimahi Utara, Kota Cimahi, Jawa Barat 40512", 0, 1, "C")
    pdf.ln(5)

    pdf.set_draw_color(255, 105, 180)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(5)

    pdf.set_text_color(0, 0, 0)
    pdf.set_font("Arial", "", 11)

    pdf.cell(100, 8, f"NIS : {siswa['salma_nis']}", 0, 0)
    pdf.cell(0, 8, f"Semester : {siswa['salma_semester']}", 0, 1)

    pdf.cell(100, 8, f"Nama : {siswa['salma_nama']}", 0, 0)
    pdf.cell(0, 8, f"Tahun Ajaran : {siswa['salma_tahun_ajaran']}", 0, 1)

    pdf.cell(0, 8, f"Kelas : {siswa['salma_nama_kelas']}", 0, 1)
    pdf.ln(4)


    pdf.set_fill_color(255, 160, 190)
    pdf.set_font("Arial", "B", 10)

    pdf.cell(10, 8, "No", 1, 0, "C", True)
    pdf.cell(55, 8, "Mata Pelajaran", 1, 0, "C", True)
    pdf.cell(25, 8, "Pengetahuan", 1, 0, "C", True)
    pdf.cell(25, 8, "Keterampilan", 1, 0, "C", True)
    pdf.cell(20, 8, "Akhir", 1, 0, "C", True)
    pdf.cell(30, 8, "Keterangan", 1, 1, "C", True)


    pdf.set_font("Arial", "", 10)
    fill = False

    for i, n in enumerate(nilai, start=1):

        pdf.set_fill_color(255, 240, 245 if fill else 255)

        pdf.cell(10, 8, str(i), 1, 0, "C", fill)
        pdf.cell(55, 8, n['salma_nama_mapel'], 1, 0, "", fill)
        pdf.cell(25, 8, str(n['salma_nilai_pengetahuan']), 1, 0, "C", fill)
        pdf.cell(25, 8, str(n['salma_nilai_keterampilan']), 1, 0, "C", fill)
        pdf.cell(20, 8, str(n['salma_nilai_akhir']), 1, 0, "C", fill)
        pdf.cell(30, 8, n['salma_keterangan'], 1, 1, "", fill)

        fill = not fill


    pdf.ln(18)
    pdf.set_font("Arial", "", 11)

    pdf.cell(60, 6, "Orang Tua / Wali", 0, 0, "C")
    pdf.cell(60, 6, "Wali Kelas", 0, 0, "C")
    pdf.cell(60, 6, "Kepala Sekolah", 0, 1, "C")

    pdf.ln(18)

    pdf.cell(60, 6, "__________________", 0, 0, "C")
    pdf.cell(60, 6, "__________________", 0, 0, "C")
    pdf.cell(60, 6, "__________________", 0, 1, "C")

    pdf.ln(3)

    pdf.cell(60, 6, "Nama Orang Tua", 0, 0, "C")
    pdf.cell(60, 6, "Nama Wali Kelas", 0, 0, "C")
    pdf.cell(60, 6, "Nama Kepala Sekolah", 0, 1, "C")


    pdf_bytes = bytes(pdf.output(dest='S'))
    pdf_stream = BytesIO(pdf_bytes)

    return send_file(
        pdf_stream,
        mimetype='application/pdf',
        download_name=f'rapor_{nis}.pdf',
        as_attachment=False
    )

@app.route('/pilih-siswa')
def pilih_siswa():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT 
            s.salma_nis,
            s.salma_nama,
            s.salma_jenis_kelamin,
            k.salma_nama_kelas,
            n.salma_semester,
            n.salma_tahun_ajaran
        FROM tbsalma_siswa s
        JOIN tbsalma_kelas k 
            ON s.salma_id_kelas = k.salma_id_kelas
        JOIN tbsalma_nilai n
            ON s.salma_nis = n.salma_nis
        GROUP BY s.salma_nis
        ORDER BY s.salma_nama
    """)

    siswa = cursor.fetchall()
    cursor.close()
    conn.close()

    return render_template("index.html", siswa=siswa)



if __name__ == "__main__":
    app.run(debug=True)
