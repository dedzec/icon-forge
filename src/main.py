#!/usr/bin/env python3
"""
Icon Forge — Gerador de ícones multiplataforma para Electron.

Recebe um PNG mestre (≥ 1024×1024 px, RGBA) e gera:
  • PNGs em múltiplos tamanhos (16–1024)
  • .ico multi-resolução (Windows)
  • .icns com variantes Retina (macOS)

Uso:
  python icon_forge.py --input icon-1024.png [--output ./output] [--deploy ~/projeto]
"""

import argparse
import shutil
import sys
import time
from pathlib import Path

from logger import logger

try:
    from PIL import Image
except ImportError:
    logger.error("Pillow não está instalado. Execute: pip install -r requirements.txt")
    print("\033[31m✗ Pillow não está instalado.\033[0m")
    print("  Execute: pip install -r requirements.txt")
    sys.exit(1)


# ---------------------------------------------------------------------------
# Constantes
# ---------------------------------------------------------------------------

PNG_SIZES = [16, 24, 32, 48, 64, 128, 256, 512, 1024]

# Tamanhos embutidos no .ico (Windows)
ICO_SIZES = [16, 24, 32, 48, 64, 128, 256]

# Tamanhos para .icns (macOS) — Pillow aceita uma lista de tamanhos
ICNS_SIZES = [16, 32, 64, 128, 256, 512, 1024]


# ---------------------------------------------------------------------------
# Cores para o terminal
# ---------------------------------------------------------------------------

class Color:
    RESET  = "\033[0m"
    GREEN  = "\033[32m"
    YELLOW = "\033[33m"
    RED    = "\033[31m"
    CYAN   = "\033[36m"
    BOLD   = "\033[1m"


def ok(msg: str) -> None:
    print(f"  {Color.GREEN}✓{Color.RESET} {msg}")


def warn(msg: str) -> None:
    print(f"  {Color.YELLOW}⚠{Color.RESET} {msg}")


def fail(msg: str) -> None:
    print(f"  {Color.RED}✗{Color.RESET} {msg}")


def header(msg: str) -> None:
    print(f"\n{Color.BOLD}{Color.CYAN}{msg}{Color.RESET}")


# ---------------------------------------------------------------------------
# Validação do PNG de entrada
# ---------------------------------------------------------------------------

def validate_input(path: Path) -> Image.Image:
    """Abre e valida o PNG mestre."""
    logger.info(f"Validando PNG de entrada: {path}")

    if not path.exists():
        logger.error(f"Arquivo não encontrado: {path}")
        fail(f"Arquivo não encontrado: {path}")
        sys.exit(1)

    img = Image.open(path)

    if img.format != "PNG":
        logger.error(f"Formato inválido: {img.format} (esperado PNG)")
        fail(f"Formato inválido: {img.format} (esperado PNG)")
        sys.exit(1)

    w, h = img.size
    if w < 1024 or h < 1024:
        logger.error(f"Tamanho insuficiente: {w}×{h} (mínimo 1024×1024)")
        fail(f"Tamanho insuficiente: {w}×{h} (mínimo 1024×1024)")
        sys.exit(1)

    if img.mode != "RGBA":
        logger.warning(f"Modo {img.mode} detectado — convertendo para RGBA")
        warn(f"Modo {img.mode} detectado — convertendo para RGBA")
        img = img.convert("RGBA")

    if w != h:
        logger.warning(f"Imagem não é quadrada ({w}×{h}) — será cortada pelo centro")
        warn(f"Imagem não é quadrada ({w}×{h}) — será cortada pelo centro")
        side = min(w, h)
        left = (w - side) // 2
        top = (h - side) // 2
        img = img.crop((left, top, left + side, top + side))

    logger.info(f"PNG mestre validado: {img.size[0]}×{img.size[1]} RGBA")
    ok(f"PNG mestre validado: {img.size[0]}×{img.size[1]} RGBA")
    return img


# ---------------------------------------------------------------------------
# Redimensionar com alta qualidade
# ---------------------------------------------------------------------------

def resize(img: Image.Image, size: int) -> Image.Image:
    """Redimensiona para size×size usando Lanczos."""
    return img.resize((size, size), Image.LANCZOS)


# ---------------------------------------------------------------------------
# Gerar PNGs individuais
# ---------------------------------------------------------------------------

def generate_pngs(img: Image.Image, output_dir: Path) -> None:
    """Gera PNGs em todos os tamanhos definidos."""
    header("Gerando PNGs")
    logger.info("Iniciando geração de PNGs")
    png_dir = output_dir / "png"
    png_dir.mkdir(parents=True, exist_ok=True)

    for size in PNG_SIZES:
        resized = resize(img, size)
        dest = png_dir / f"{size}x{size}.png"
        resized.save(dest, format="PNG", optimize=True)
        logger.info(f"PNG gerado: {size}×{size} → {dest}")
        ok(f"{size}×{size}  →  {dest}")

    logger.info(f"{len(PNG_SIZES)} PNGs gerados com sucesso")


# ---------------------------------------------------------------------------
# Gerar .ico (Windows)
# ---------------------------------------------------------------------------

def generate_ico(img: Image.Image, output_dir: Path) -> None:
    """Gera um .ico multi-resolução para Windows."""
    header("Gerando .ico (Windows)")
    logger.info("Iniciando geração de .ico (Windows)")

    dest = output_dir / "icon.ico"

    # Pillow ICO: salvar a maior imagem e declarar todos os tamanhos desejados.
    # O Pillow redimensiona internamente para cada tamanho listado em `sizes`.
    largest = resize(img, max(ICO_SIZES))
    largest.save(
        dest,
        format="ICO",
        sizes=[(s, s) for s in ICO_SIZES],
    )
    logger.info(f"icon.ico gerado: {dest} ({len(ICO_SIZES)} resoluções)")
    ok(f"icon.ico  →  {dest}  ({len(ICO_SIZES)} resoluções)")


# ---------------------------------------------------------------------------
# Gerar .icns (macOS)
# ---------------------------------------------------------------------------

def generate_icns(img: Image.Image, output_dir: Path) -> None:
    """Gera um .icns para macOS (Pillow suporta nativamente no Python)."""
    header("Gerando .icns (macOS)")
    logger.info("Iniciando geração de .icns (macOS)")

    # Pillow: ao salvar como ICNS, aceita append_images com os tamanhos extras
    icns_images = [resize(img, s) for s in ICNS_SIZES]

    dest = output_dir / "icon.icns"
    icns_images[0].save(
        dest,
        format="ICNS",
        append_images=icns_images[1:],
    )
    logger.info(f"icon.icns gerado: {dest} ({len(ICNS_SIZES)} resoluções)")
    ok(f"icon.icns  →  {dest}  ({len(ICNS_SIZES)} resoluções)")


# ---------------------------------------------------------------------------
# Deploy para projeto Electron
# ---------------------------------------------------------------------------

def deploy_to_project(output_dir: Path, project_dir: Path) -> None:
    """Copia icon.ico, icon.icns e icon.png para <projeto>/src/assets/."""
    header("Deploy para projeto Electron")
    logger.info(f"Iniciando deploy para: {project_dir}")
    assets_dir = project_dir / "src" / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)

    files_to_copy = {
        "icon.ico":  output_dir / "icon.ico",
        "icon.icns": output_dir / "icon.icns",
        "icon.png":  output_dir / "png" / "1024x1024.png",
    }

    for name, src in files_to_copy.items():
        if src.exists():
            dest = assets_dir / name
            shutil.copy2(src, dest)
            logger.info(f"Deploy: {name} → {dest}")
            ok(f"{name}  →  {dest}")
        else:
            logger.warning(f"{name} não encontrado em {src} — pulando")
            warn(f"{name} não encontrado em {src} — pulando")

    logger.info(f"Deploy concluído em {assets_dir}")


# ---------------------------------------------------------------------------
# Resumo final
# ---------------------------------------------------------------------------

def print_summary(output_dir: Path, deploy_dir: Path | None) -> None:
    """Imprime um resumo do que foi gerado."""
    header("Resumo")

    png_count = len(list((output_dir / "png").glob("*.png"))) if (output_dir / "png").exists() else 0
    ico_exists = (output_dir / "icon.ico").exists()
    icns_exists = (output_dir / "icon.icns").exists()

    logger.info(f"Resumo: {png_count} PNGs | ico={'✓' if ico_exists else '✗'} | icns={'✓' if icns_exists else '✗'} | saída={output_dir.resolve()}")

    print(f"  PNGs gerados:  {Color.GREEN}{png_count}{Color.RESET}")
    print(f"  icon.ico:      {'✓' if ico_exists else '✗'}")
    print(f"  icon.icns:     {'✓' if icns_exists else '✗'}")
    print(f"  Pasta saída:   {output_dir.resolve()}")

    if deploy_dir:
        logger.info(f"Deploy em: {deploy_dir.resolve() / 'src' / 'assets'}")
        print(f"  Deploy:        {deploy_dir.resolve() / 'src' / 'assets'}")

    print()


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="icon_forge",
        description="Gera ícones multiplataforma (PNG, ICO, ICNS) a partir de um PNG mestre.",
    )
    parser.add_argument(
        "--input", "-i",
        required=True,
        type=Path,
        help="Caminho do PNG mestre (≥ 1024×1024, RGBA)",
    )
    parser.add_argument(
        "--output", "-o",
        type=Path,
        default=Path("./output"),
        help="Pasta de saída (padrão: ./output)",
    )
    parser.add_argument(
        "--deploy", "-d",
        type=Path,
        default=None,
        help="Caminho raiz do projeto Electron para copiar icon.ico/icns/png em src/assets/",
    )
    return parser.parse_args()


def main() -> None:
    print(f"\n{Color.BOLD}🔨 Icon Forge{Color.RESET} — Gerador de ícones para Electron\n")

    args = parse_args()
    start_time = time.time()

    logger.info("="*60)
    logger.info("Icon Forge iniciado")
    logger.info(f"Input: {args.input} | Output: {args.output} | Deploy: {args.deploy or 'N/A'}")

    try:
        # Validar entrada
        img = validate_input(args.input)

        # Criar pasta de saída
        args.output.mkdir(parents=True, exist_ok=True)

        # Gerar tudo
        generate_pngs(img, args.output)
        generate_ico(img, args.output)
        generate_icns(img, args.output)

        # Deploy (opcional)
        if args.deploy:
            deploy_to_project(args.output, args.deploy)

        # Resumo
        print_summary(args.output, args.deploy)

        elapsed = time.time() - start_time
        logger.info(f"Icon Forge concluído com sucesso em {elapsed:.2f}s")
        logger.info("="*60)
        print(f"{Color.GREEN}{Color.BOLD}✓ Concluído!{Color.RESET}\n")

    except Exception as e:
        elapsed = time.time() - start_time
        logger.error(f"Erro inesperado após {elapsed:.2f}s: {e}", exc_info=True)
        fail(f"Erro inesperado: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
