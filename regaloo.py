
from flask import Flask, render_template_string

app = Flask(__name__)

pagina = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Para mi amiga especial ❤️ | AYCA</title>

<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    min-height: 100vh;
    padding: 25px 12px;
    display: flex;
    justify-content: center;
    align-items: center;
    font-family: Arial, sans-serif;
    background: linear-gradient(135deg, #ffc1d9, #ff80ab, #ffd1e5);
    color: #ad1457;
    overflow-x: hidden;
}

.carta {
    background: white;
    padding: 30px 22px;
    width: 95%;
    max-width: 850px;
    border-radius: 30px;
    text-align: center;
    box-shadow: 0 10px 40px #a0005040;
    position: relative;
    z-index: 2;
    margin: 15px auto;
}

h1 {
    color: #e91e63;
    font-size: clamp(25px, 5vw, 36px);
}

p {
    font-size: 17px;
    line-height: 1.7;
}

.corazon {
    font-size: 65px;
    animation: latir 1s infinite;
}

@keyframes latir {
    50% { transform: scale(1.2); }
}

button {
    background: #e91e63;
    color: white;
    border: none;
    padding: 15px 23px;
    border-radius: 30px;
    font-size: 17px;
    cursor: pointer;
    margin-top: 15px;
    box-shadow: 0 5px 15px #e91e6360;
    transition: .3s;
}

button:hover {
    background: #c2185b;
    transform: scale(1.06);
}

#mensaje {
    display: none;
    animation: aparecer 1.2s;
}

@keyframes aparecer {
    from {
        opacity: 0;
        transform: scale(.8);
    }
    to {
        opacity: 1;
        transform: scale(1);
    }
}

.firma {
    margin-top: 24px;
    color: #e91e63;
    font-size: 15px;
    font-weight: bold;
    letter-spacing: 2px;
}

/* OSITOS */

.ositos {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 35px;
    margin: 30px 0;
    flex-wrap: wrap;
}

.oso {
    font-size: 85px;
    display: inline-block;
    animation: bailar 2s infinite ease-in-out;
}

.oso:nth-child(2) {
    animation-delay: .5s;
}

@keyframes bailar {
    0%, 100% { transform: translateY(0) rotate(-5deg); }
    50% { transform: translateY(-18px) rotate(5deg); }
}

/* FLORES */

.flores {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 15px;
    margin: 25px 0;
}

.flor {
    font-size: 45px;
    display: inline-block;
    animation: flor 2.5s infinite ease-in-out;
}

.flor:nth-child(even) {
    animation-delay: .7s;
}

@keyframes flor {
    0%, 100% { transform: rotate(-12deg) scale(1); }
    50% { transform: rotate(12deg) scale(1.2); }
}

/* CORAZONES FLOTANTES */

.flotante {
    position: fixed;
    bottom: -40px;
    animation: subir 6s linear forwards;
    font-size: 25px;
    z-index: 1;
    pointer-events: none;
}

@keyframes subir {
    to {
        transform: translateY(-110vh) rotate(360deg);
        opacity: 0;
    }
}

/* OSITOS Y FLORES DECORATIVOS */

.decoracion {
    font-size: 35px;
    margin: 12px;
    animation: flotar 3s infinite ease-in-out;
}

@keyframes flotar {
    50% { transform: translateY(-12px); }
}

#final {
    display: none;
    background: #fff0f6;
    border-radius: 20px;
    padding: 20px;
    margin-top: 20px;
    animation: aparecer 1s;
    color: #c2185b;
}

@media (max-width: 520px) {
    .carta {
        padding: 25px 14px;
    }

    .oso {
        font-size: 70px;
    }

    .flor {
        font-size: 35px;
    }
}
</style>
</head>

<body>

<div class="carta" id="inicio">

    <div class="corazon">💗</div>

    <div class="decoracion">🧸🌷🧸</div>

    <h1>Hola, amiga ❤️</h1>

    <p>
        Tengo una pequeña sorpresa para ti...
        <br>
        ¿Quieres descubrirla?
    </p>

    <div class="flores">
        <span class="flor">🌸</span>
        <span class="flor">🌷</span>
        <span class="flor">🌹</span>
        <span class="flor">🌼</span>
    </div>

    <button onclick="entrar()">
        Descubrir mi sorpresa 💖
    </button>

    <div class="firma">AYCA ❤️</div>

</div>

<div class="carta" id="mensaje">

    <div class="corazon">❤️</div>

    <h1>¡GRACIAS POR TU AMISTAD! 🌷</h1>

    <p>
        Gracias por cada momento, cada risa y cada recuerdo.
        Quería dedicarte este pequeño detalle para recordarte
        lo especial que eres como amiga. 🥹
    </p>

    <h2>Un pequeño mundo para ti 🌸</h2>

    <div class="ositos">
        <span class="oso">🧸</span>
        <span class="oso">🐻‍❄️</span>
        <span class="oso">🧸</span>
    </div>

    <div class="flores">
        <span class="flor">🌸</span>
        <span class="flor">🌷</span>
        <span class="flor">🌹</span>
        <span class="flor">🌻</span>
        <span class="flor">🌺</span>
    </div>

    <p>
        Nunca olvides lo valiosa que eres.
        Espero que la vida te regale muchísimas razones para sonreír.
        Que nunca te falten flores, abrazos y momentos felices. 💕
    </p>

    <button onclick="mostrarFinal()">
        Abrir el último mensajito 💌
    </button>

    <div id="final">
        <div style="font-size:65px;">🧸💗🌷</div>

        <h2>Un abrazo enorme para ti ❤️</h2>

        <p>
            Gracias por formar parte de mi vida.
            Que nuestra amistad siga sumando recuerdos bonitos.
            ¡Te deseo siempre lo mejor! 🥹
        </p>

        <div style="font-size:40px;">🌸🌹🌼</div>

        <strong>Con mucho cariño TU EX NIÑOOOOO Ayca. </strong>
    </div>

    <div class="firma">
        HECHO CON MUCHO CARIÑO POR AYCA   ESPERO Q TE GUSTE LUCYYY Y CUANTO LO CALIFICASSSS
    </div>

</div>

<script>
function entrar() {
    document.getElementById("inicio").style.display = "none";
    document.getElementById("mensaje").style.display = "block";

    window.scrollTo({
        top: 0,
        behavior: "smooth"
    });
}

function mostrarFinal() {
    const final = document.getElementById("final");

    if (final.style.display === "none" ||
        final.style.display === "") {
        final.style.display = "block";
    } else {
        final.style.display = "none";
    }
}

function crearDecoracion() {
    const elementos = ["💗", "🌸", "🌷", "💕", "🌹", "✨"];

    const elemento = document.createElement("div");

    elemento.className = "flotante";
    elemento.textContent =
        elementos[Math.floor(Math.random() * elementos.length)];

    elemento.style.left = Math.random() * 100 + "vw";

    elemento.style.animationDuration =
        (4 + Math.random() * 4) + "s";

    document.body.appendChild(elemento);

    setTimeout(() => elemento.remove(), 8000);
}

setInterval(crearDecoracion, 500);
</script>

</body>
</html>
"""

@app.route("/")
def inicio():
    return render_template_string(pagina)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
