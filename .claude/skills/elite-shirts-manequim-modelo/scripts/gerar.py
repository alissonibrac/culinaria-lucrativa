#!/usr/bin/env python3
"""Gera manequim fantasma ou modelo IA editando a foto real via Gemini (Nano Banana).
Uso: GEMINI_API_KEY=... python3 gerar.py manequim|modelo entrada.jpg saida.webp
A chave fica só no ambiente. Requer Pillow para salvar em webp 900x1200."""
import base64, json, os, sys, urllib.request

PROMPTS = {
    "manequim": ("Transform this exact t-shirt photo into a ghost mannequin product shot: "
                 "the same shirt floating in the shape of an invisible torso, front view, "
                 "clean light studio background, soft shadow below. Keep the exact same color, "
                 "fabric texture, collar, tag, logo and print - do not redraw, move, resize or "
                 "improve the logo/print. Remove hanger, table, props and background. "
                 "Vertical 3:4 composition, shirt centered, full garment visible."),
    "modelo": ("Show a person wearing this exact t-shirt, front view, clean light studio "
               "background, natural pose. Keep the exact same shirt color, collar, logo and "
               "print - do not redraw, move, resize or improve the logo/print. "
               "Vertical 3:4 composition. Illustrative AI model photo."),
}

def main():
    if len(sys.argv) != 4 or sys.argv[1] not in PROMPTS:
        sys.exit(__doc__)
    mode, src, dst = sys.argv[1], sys.argv[2], sys.argv[3]
    key = os.environ.get("GEMINI_API_KEY") or sys.exit("Defina GEMINI_API_KEY no ambiente.")
    mime = "image/png" if src.lower().endswith(".png") else "image/jpeg"
    body = {"contents": [{"parts": [
        {"text": PROMPTS[mode]},
        {"inline_data": {"mime_type": mime,
                         "data": base64.b64encode(open(src, "rb").read()).decode()}},
    ]}]}
    req = urllib.request.Request(
        "https://generativelanguage.googleapis.com/v1beta/models/"
        "gemini-2.5-flash-image:generateContent",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": key})
    resp = json.load(urllib.request.urlopen(req, timeout=180))
    for part in resp["candidates"][0]["content"]["parts"]:
        data = part.get("inlineData", {}).get("data") or part.get("inline_data", {}).get("data")
        if data:
            raw = base64.b64decode(data)
            break
    else:
        sys.exit(f"Sem imagem na resposta: {json.dumps(resp)[:500]}")
    try:
        from PIL import Image
        import io
        im = Image.open(io.BytesIO(raw)).convert("RGB")
        im = im.resize((900, 1200), Image.LANCZOS)
        im.save(dst, "WEBP", quality=82, method=6)
        im.resize((480, 640), Image.LANCZOS).save(dst.replace(".webp", "-sm.webp"), "WEBP", quality=80, method=6)
    except ImportError:
        open(dst, "wb").write(raw)
    print("OK", dst, "- confira logo/estampa/cor antes de publicar.")

if __name__ == "__main__":
    main()
