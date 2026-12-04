# Integrar el acceso en el portal anterior
Se propone un repositorio separado para no sobrescribir el portal existente. Una vez tengas la URL pública definitiva, abre el repositorio original y edita `Souft_Clean_Group_GitHub/index.html`. Busca el botón «Ver las 20 situaciones laborales» de la sección de inicio y, justo después de su etiqueta de cierre `</button>`, agrega este enlace (sustituye la URL de ejemplo por la verdadera):

```html
<a class="gallery-link" href="https://TU-PROYECTO.vercel.app/" target="_blank" rel="noopener" style="margin-left:8px;text-decoration:none">🎮 Misión Cero Accidentes</a>
```

Guarda con Commit changes. Comprueba que el enlace abre el juego desde la página publicada. No cambies el archivo `index.html` raíz del repositorio original, que solo redirige a la subcarpeta del portal. Este paso no se ha ejecutado.
