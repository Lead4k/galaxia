from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "galaxy_nasa"

# ================= DATABASE =================

def conectar():
    return sqlite3.connect("database.db")

def criar_db():
    conn = conectar()
    conn.execute("""
    CREATE TABLE IF NOT EXISTS usuarios(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        email TEXT,
        senha TEXT
    )
    """)
    conn.close()

criar_db()

# ================= LOGIN =================

@app.route("/")
def home():
    return redirect("/login")


@app.route("/login", methods=["GET","POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        senha = request.form["senha"]

        conn = conectar()
        user = conn.execute(
            "SELECT * FROM usuarios WHERE email=? AND senha=?",
            (email,senha)
        ).fetchone()
        conn.close()

        if user:
            session["usuario"] = user[1]
            return redirect("/curiosidades")

    return render_template("login.html")


# ================= CADASTRO =================

@app.route("/cadastro", methods=["GET","POST"])
def cadastro():

    if request.method == "POST":

        nome=request.form["nome"]
        email=request.form["email"]
        senha=request.form["senha"]

        conn = conectar()
        conn.execute(
            "INSERT INTO usuarios(nome,email,senha) VALUES(?,?,?)",
            (nome,email,senha)
        )
        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("cadastro.html")


# ================= CURIOSIDADES NASA =================

@app.route("/curiosidades")
def curiosidades():

    if "usuario" not in session:
        return redirect("/login")

    return render_template(
        "curiosidades.html",
        nome=session["usuario"]
    )


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


app.run(debug=True)