#!/bin/bash
#
# Icon Forge — Script de inicialização
# Facilita a execução do gerador de ícones
#

set -e

# Cores
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
BOLD='\033[1m'
NC='\033[0m'

# Diretório do script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Ativar ambiente virtual
if [ -d "venv" ]; then
    source venv/bin/activate
else
    echo -e "${RED}✗ Ambiente virtual não encontrado. Execute ./setup.sh primeiro.${NC}"
    exit 1
fi

# Valores padrão
INPUT="input/icon.png"
OUTPUT="output"
DEPLOY=""

# Processar argumentos
show_help() {
    echo -e "${BOLD}${CYAN}🔨 Icon Forge${NC} — Gerador de ícones para Electron"
    echo ""
    echo -e "${BOLD}Uso:${NC}"
    echo -e "  ${GREEN}./start.sh${NC}                                  # Gerar com input/icon.png"
    echo -e "  ${GREEN}./start.sh --input meu-icone.png${NC}            # PNG customizado"
    echo -e "  ${GREEN}./start.sh --output ./meus-icones${NC}           # Pasta de saída customizada"
    echo -e "  ${GREEN}./start.sh --deploy ~/Documents/assets-store${NC} # Gerar e copiar para projeto"
    echo ""
    echo -e "${BOLD}Opções:${NC}"
    echo -e "  ${YELLOW}-i, --input${NC}   <arquivo>   PNG mestre (≥ 1024×1024, RGBA)"
    echo -e "  ${YELLOW}-o, --output${NC}  <pasta>     Pasta de saída (padrão: ./output)"
    echo -e "  ${YELLOW}-d, --deploy${NC}  <projeto>   Copiar ícones para src/assets/ do projeto"
    echo -e "  ${YELLOW}-h, --help${NC}                Mostrar esta ajuda"
    echo ""
}

while [[ $# -gt 0 ]]; do
    case "$1" in
        -i|--input)
            INPUT="$2"
            shift 2
            ;;
        -o|--output)
            OUTPUT="$2"
            shift 2
            ;;
        -d|--deploy)
            DEPLOY="--deploy $2"
            shift 2
            ;;
        -h|--help)
            show_help
            exit 0
            ;;
        *)
            echo -e "${RED}✗ Opção desconhecida: $1${NC}"
            show_help
            exit 1
            ;;
    esac
done

# Verificar se o input existe
if [ ! -f "$INPUT" ]; then
    echo -e "${RED}✗ Arquivo não encontrado: ${INPUT}${NC}"
    echo -e "  Coloque seu PNG mestre em ${YELLOW}input/icon.png${NC} ou use ${YELLOW}--input <arquivo>${NC}"
    exit 1
fi

# Executar
python src/main.py --input "$INPUT" --output "$OUTPUT" $DEPLOY
