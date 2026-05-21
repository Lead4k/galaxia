from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "segredo"


# ================= BANCO =================

def conectar():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn


def criar_tabela():

    with conectar() as conn:

        conn.execute("""

        CREATE TABLE IF NOT EXISTS usuarios(

            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            email TEXT UNIQUE,
            senha TEXT

        )

        """)

criar_tabela()


# ================= INDEX =================

@app.route("/")
def index():
    return render_template("index.html")


# ================= LOGIN =================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        senha = request.form["senha"]

        with conectar() as conn:

            usuario = conn.execute(
                "SELECT * FROM usuarios WHERE email=? AND senha=?",
                (email, senha)
            ).fetchone()

        if usuario:

            session["usuario"] = usuario["nome"]

            return redirect("/curiosidades")

    return render_template("login.html")


# ================= CADASTRO =================

@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():

    if request.method == "POST":

        nome = request.form["nome"]
        email = request.form["email"]
        senha = request.form["senha"]

        with conectar() as conn:

            conn.execute(
                "INSERT INTO usuarios(nome,email,senha) VALUES(?,?,?)",
                (nome, email, senha)
            )

        session["usuario"] = nome

        return redirect("/curiosidades")

    return render_template("cadastro.html")


# ================= CURIOSIDADES =================

@app.route("/curiosidades")
def curiosidades():

    if "usuario" not in session:
        return redirect("/login")

    return render_template(
        "curiosidades.html",
        nome=session["usuario"]
    )


# ================= LOGOUT =================

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")


app.run(debug=True)