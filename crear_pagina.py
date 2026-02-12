html = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Jacqueline 💖</title>

<style>
body {
    margin: 0;
    padding: 0;
    background: #ffe6eb;
    font-family: Arial, sans-serif;
    text-align: center;
    overflow: hidden;
}

.pantalla {
    min-height: 100vh;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
}

img {
    width: 80%;
    max-width: 280px;
    border-radius: 20px;
    margin: 10px;
}

button {
    padding: 12px 25px;
    margin: 10px;
    font-size: 18px;
    border: none;
    border-radius: 20px;
    cursor: pointer;
    position: relative;
}

#btn-si {
    background: #ff4d6d;
    color: white;
}

#btn-no {
    background: #ccc;
    position: absolute;
}

#mensaje {
    display: none;
}

/* Corazones */
.corazones {
    position: fixed;
    top: -10%;
    left: 0;
    width: 100%;
    font-size: 30px;
    animation: caer 12s linear infinite;
}

@keyframes caer {
    0% { transform: translateY(0); }
    100% { transform: translateY(110vh); }
}
</style>
</head>

<body>

<audio id="musica" loop>
    <source src="musica.mp3" type="audio/mpeg">
</audio>

<div id="inicio" class="pantalla">
    <h1>Jacqueline 💖</h1>
    <h2>San Valentine’s Day</h2>

    <img src="foto1.jpg">
    <img src="foto2.jpg">

    <button id="btn-si" onclick="mostrarMensaje()">Sí 💖</button>
    <button id="btn-no">No 😅</button>
</div>

<div id="mensaje" class="pantalla">
    <h1>💘 Para ti 💘</h1>
    <p>
    Gracias por ser la mujer que has sido todo este tiempo.<br><br>
    Eres mi mujer y no te cambiaría por nada en el mundo.<br><br>
    Gracias por tu apoyo incondicional.<br><br>
    Te amo y gracias por ser mi San Valentín.<br><br>
    <strong>(Válido por una cena romántica 🍷🌹)</strong>
    </p>

    <button onclick="toggleMusica()">🎵 Pausar / Reproducir</button>
</div>

<div class="corazones">💖 💕 💗 💘 💞</div>

<script>
function mostrarMensaje() {
    document.getElementById("inicio").style.display = "none";
    document.getElementById("mensaje").style.display = "flex";
    document.getElementById("musica").play();
}

function toggleMusica() {
    var audio = document.getElementById("musica");
    audio.paused ? audio.play() : audio.pause();
}

/* BOTÓN QUE SE MUEVE */
const btnNo = document.getElementById("btn-no");

btnNo.addEventListener("mouseover", moverBoton);
btnNo.addEventListener("touchstart", moverBoton);

function moverBoton() {
    const x = Math.random() * (window.innerWidth - 100);
    const y = Math.random() * (window.innerHeight - 50);
    btnNo.style.left = x + "px";
    btnNo.style.top = y + "px";
}
</script>

</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Página creada correctamente ❤️")