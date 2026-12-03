# Gusanito / Snake

Una primera versión del clásico juego Snake hecha con Python y Pygame, preparada para ejecutarse en el navegador mediante Pygbag.

## Ejecutar en GitHub Codespaces

1. Abre el repositorio en un Codespace.
2. En la terminal instala las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

3. Inicia el servidor web del juego:

   ```bash
   python -m pygbag --bind 0.0.0.0 --port 8000 .
   ```

4. Cuando Codespaces indique que el puerto `8000` está disponible, abre ese puerto en el navegador. La primera compilación puede tardar un poco.

## Controles

- Flechas o `W`, `A`, `S`, `D` para moverte.
- `R` para reiniciar después de perder.
- La serpiente cruza los bordes de la pantalla.

También se puede ejecutar localmente con `python main.py` después de instalar las dependencias.
