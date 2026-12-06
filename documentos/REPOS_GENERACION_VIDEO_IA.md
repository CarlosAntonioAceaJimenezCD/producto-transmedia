# Repositorios de GitHub para generación de videos con IA

**Fecha de consulta:** 6 de diciembre de 2026 · Stars y URLs obtenidos de la API pública de GitHub.

## 1. Modelos de generación de video (texto→video / imagen→video)

| Repositorio | Stars | Enlace | Para qué sirve |
|---|---:|---|---|
| **Stability-AI/generative-models** | 27 356 | https://github.com/Stability-AI/generative-models | Stable Video Diffusion y modelos generativos de Stability AI |
| **hpcaitech/Open-Sora** | 29 978 | https://github.com/hpcaitech/Open-Sora | Texto→video eficiente, clon abierto de Sora |
| **Wan-Video/Wan2.2** | 19 288 | https://github.com/Wan-Video/Wan2.2 | Generación de video a gran escala (versión más reciente) |
| **Wan-Video/Wan2.1** | 17 576 | https://github.com/Wan-Video/Wan2.1 | Versión anterior de Wan |
| **zai-org/CogVideo** | 13 251 | https://github.com/zai-org/CogVideo | CogVideoX: texto e imagen a video |
| **Tencent-Hunyuan/HunyuanVideo** | 12 878 | https://github.com/Tencent-Hunyuan/HunyuanVideo | Modelo grande de generación de video de Tencent |
| **PKU-YuanGroup/Open-Sora-Plan** | 12 201 | https://github.com/PKU-YuanGroup/Open-Sora-Plan | Reproducción abierta de Sora |
| **guoyww/AnimateDiff** | 12 309 | https://github.com/guoyww/AnimateDiff | Anima imágenes con movimiento (popular en difusión) |
| **Lightricks/LTX-Video** | 11 621 | https://github.com/Lightricks/LTX-Video | Video rápido de alta resolución |
| **open-mmlab/mmagic** | 7 485 | https://github.com/open-mmlab/mmagic | Caja de herramientas multimodal: imagen, video y edición |
| **showlab/Tune-A-Video** | 4 349 | https://github.com/showlab/Tune-A-Video | Ajuste de un video con una sola escena (ICCV 2023) |
| **invoke-ai/InvokeAI** | 29 252 | https://github.com/invoke-ai/InvokeAI | Interfaz creativa local con generación de imagen y video |
| **modelscope/modelscope** | 9 253 | https://github.com/modelscope/modelscope | Model-as-a-Service, incluye modelos de video |

## 2. Video con personas que hablan / animación de guion

| Repositorio | Stars | Enlace | Para qué sirve |
|---|---:|---|---|
| **MeiGen-AI/InfiniteTalk** | 8 530 | https://github.com/MeiGen-AI/InfiniteTalk | Video hablante de duración ilimitada (imagen→video) |
| **LingyiChen-AI/AIComicBuilder** | 2 006 | https://github.com/LingyiChen-AI/AIComicBuilder | Convierte guiones en cómics animados con IA |
| **facebookresearch/AnimatedDrawings** | 12 813 | https://github.com/facebookresearch/AnimatedDrawings | Anima dibujos de figuras humanas (muy usable para explainers) |

## 3. Video programático (no IA generativa, pero ideal para datos)

Estos no «inventan» imágenes: **dibujan exactamente lo que tú defines**, por lo que son más confiables para gráficos con cifras y fuentes.

| Repositorio | Stars | Enlace | Para qué sirve |
|---|---:|---|---|
| **remotion-dev/remotion** | 78 023 | https://github.com/remotion-dev/remotion | Hacer videos con React; perfecto para animated explainers con datos |
| **ManimCommunity/manim** | 43 611 | https://github.com/ManimCommunity/manim | Animaciones matemáticas y de datos en Python |
| **motion-canvas/motion-canvas** | 20 795 | https://github.com/motion-canvas/motion-canvas | Animación 2D con código y editor visual |
| **midrender/revideo** | 4 264 | https://github.com/midrender/revideo | Crear videos con código (TypeScript) |

## 4. Voz (ya instalado en esta máquina)

- **rany2/edge-tts** — https://github.com/rany2/edge-tts — clonado en `~/herramientas/edge-tts` y ejecutable instalado.
- Voz cubana disponible: **`es-CU-ManuelNeural`** (masculina) y `es-CU-BelkysNeural` (femenina).
- Uso: `edge-tts --voice es-CU-ManuelNeural --file tu_guion.txt --write-media voz.mp3`
- **El texto lo escribes tú**; la herramienta solo lo lee.

## 5. Recomendación para tu caso

Tu video es **5:00 de motion graphics con una cifra y una fuente en pantalla**. Por eso:

1. **Para el video principal**: usa **Remotion**, **Motion Canvas** o **Manim** (sección 3). Te dan control exacto del número, la etiqueta «proyectado» y la fuente. No dependen de GPU ni de modelos que alucinen cifras.
2. **Para planos de relleno o metáforas visuales** (una obra, chips, data centers): **AnimatedDrawings** o modelos como **LTX-Video / CogVideoX / Wan2.2**, siempre etiquetados como ilustración, nunca como evidencia.
3. **Para la voz**: `edge-tts` con voz cubana, con tu guion.
4. Evita clonar la voz de economistas o expertos reales: sería suplantación. Usa voz sintética identificada.

## 6. Advertencias

- Los modelos de video generativo consumen mucha GPU (muchos requieren 24–80 GB de VRAM) y pueden tardar minutos por clip.
- Ningún modelo generativo debe escribir ni alterar las cifras del guion: las cifras vienen del `KIT_DATOS_GUION.md`.
- Verifica siempre la licencia del modelo antes de publicar.
- Los repos cambian: stars y nombres son de la consulta del 6 dic 2026.
