# Icon Forge

Gerador de ícones multiplataforma para projetos Electron.

Recebe um PNG mestre (1024×1024) e produz automaticamente:
- **PNGs** em 9 tamanhos (16 a 1024)
- **`.ico`** multi-resolução para Windows
- **`.icns`** com variantes Retina para macOS

## Instalação

```bash
cd ~/Documents/icon-forge
pip install -r requirements.txt
```

## Uso

```bash
# Gerar tudo na pasta output/
python icon_forge.py --input icon-1024.png

# Pasta de saída customizada
python icon_forge.py --input icon-1024.png --output ./my-icons

# Gerar e copiar direto para o projeto Electron
python icon_forge.py --input icon-1024.png --deploy ~/Documents/assets-store
```

## O que é gerado

```
output/
├── png/
│   ├── 16x16.png
│   ├── 24x24.png
│   ├── 32x32.png
│   ├── 48x48.png
│   ├── 64x64.png
│   ├── 128x128.png
│   ├── 256x256.png
│   ├── 512x512.png
│   └── 1024x1024.png
├── icon.ico        ← Windows
└── icon.icns       ← macOS
```

## Flag `--deploy`

Quando usada, copia automaticamente para `<projeto>/src/assets/`:
- `icon.png` (1024×1024 — Linux)
- `icon.ico` (Windows)
- `icon.icns` (macOS)

## Requisitos

- Python 3.10+
- Pillow ≥ 10.0
- PNG de entrada: **1024×1024 px**, RGBA (fundo transparente)
