"""Prepara as imagens dos produtos para o site, a partir dos repositórios de cada sistema.

Uso: python scripts/telas.py <pasta com os repositórios clonados>

As telas são as da apresentação pública de cada produto (empresas modelo, dados fictícios). Nunca usar tela de cliente.
Grava em public/img/produtos (símbolos), public/img/telas (telas) e public/img/clientes (logos de clientes que
autorizaram), em WebP.
"""
import sys
from pathlib import Path
from PIL import Image, ImageChops

RAIZ = Path(__file__).resolve().parent.parent
IMG = RAIZ / "public/img"
H = "habitway/public/apresentacao/"
F = "Finanway/public/apresentacao/"
L = "Luminexus/public/sobre/"
P = "PedeMais/docs/apresentacao/telas/"

SIMBOLOS = {
    "finanway": "Finanway/public/icon-512.png",
    "habitway": "habitway/public/logo-transparente.webp",
    "luminway": "Luminexus/public/identidade/luminway-icone-t-512.png",
    "pedemais": "PedeMais/apps/web/public/brand/icon-192.png",
}

# só clientes que autorizaram nome e logo (28/12/2026)
CLIENTES = {
    "agroaves": "AgroAves/public/logo.png",
    "metanoia": "controle-metanoia-radical/inscricoes/icones/logo-original.png",
}

# nome: (origem, recorte em % (esq, topo, dir, base) ou None, largura final)
TELAS = {
    "finanway-painel": (F + "painel.webp", None, 1280),
    "finanway-fluxo": (F + "fluxo.webp", (17, 0, 100, 100), 1000),
    "finanway-cel": (F + "cel-bolso-resumo.webp", None, 420),
    "habitway-funil": (H + "funil.webp", (16.6, 0, 100, 100), 1000),
    "habitway-cobrancas": (H + "cobrancas.webp", None, 1280),
    "habitway-cel": (H + "cel-inicio.webp", None, 460),
    "luminway-painel": (L + "02-painel-14-0-100-74.webp", None, 1100),
    "luminway-escalas": (L + "08-montar-escalas-14-0-100-55.webp", None, 1100),
    "luminway-cel": (L + "42-celular-inicio-membro-0-0-100-90.webp", None, 460),
    "pedemais-mapa": (P + "59-cliente-entregas-ao-vivo.jpg", None, 1280),
    "pedemais-cel": (P + "42-entregador-oferta.jpg", None, 460),
}


def aparar(img: Image.Image) -> Image.Image:
    caixa = img.getchannel("A").point(lambda a: 255 if a > 24 else 0).getbbox()
    return img.crop(caixa)


MENOR_LARGA, MENOR_CEL = 640, 240


def main() -> None:
    origem = Path(sys.argv[1])
    (IMG / "produtos").mkdir(parents=True, exist_ok=True)
    (IMG / "telas").mkdir(parents=True, exist_ok=True)
    for nome, arq in SIMBOLOS.items():
        img = Image.open(origem / arq).convert("RGBA")
        if nome == "habitway":  # a arte traz o nome embaixo: fica só o símbolo
            img = img.crop((0, 0, img.width, int(img.height * 0.655)))
        img = aparar(img)
        img.thumbnail((240, 240), Image.LANCZOS)
        img.save(IMG / f"produtos/{nome}.webp", quality=88, method=6)
    (IMG / "clientes").mkdir(parents=True, exist_ok=True)
    for nome, arq in CLIENTES.items():
        img = Image.open(origem / arq).convert("RGBA")
        fundo = Image.new("RGBA", img.size, (255, 255, 255, 255))
        fundo.alpha_composite(img)
        img = fundo.convert("RGB").point(lambda v: 255 if v >= 240 else v)  # tira a sujeira do fundo branco
        img = img.crop(ImageChops.invert(img.convert("L")).point(lambda v: 255 if v > 40 else 0).getbbox())
        img.thumbnail((480, 264), Image.LANCZOS)
        img.save(IMG / f"clientes/{nome}.webp", quality=90, method=6)
    for nome, (arq, recorte, largura) in TELAS.items():
        img = Image.open(origem / arq).convert("RGB")
        if recorte:
            e, t, d, b = recorte
            img = img.crop((round(img.width * e / 100), round(img.height * t / 100), round(img.width * d / 100), round(img.height * b / 100)))
        if img.width > largura:
            img = img.resize((largura, round(img.height * largura / img.width)), Image.LANCZOS)
        img.save(IMG / f"telas/{nome}.webp", quality=80, method=6)
        # versão menor para o celular (srcset no HTML): 640 px nas telas largas, 240 px nas de celular
        menor = MENOR_LARGA if img.width >= 1000 else MENOR_CEL
        if img.width > menor:
            img.resize((menor, round(img.height * menor / img.width)), Image.LANCZOS).save(
                IMG / f"telas/{nome}-{menor}.webp", quality=80, method=6)
    for f in sorted(IMG.rglob("*.webp")):
        print(f.relative_to(RAIZ).as_posix(), Image.open(f).size, f.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
