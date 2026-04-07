#!/bin/bash

# Icon Forge — Script de configuração do ambiente

set -e

GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m'

echo -e "${CYAN}🔨 Configurando ambiente Icon Forge...${NC}"
echo ""

# Verificar se Python está instalado
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}✗ Python 3 não encontrado. Instale o Python 3.10+ para continuar.${NC}"
    exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
echo -e "  Python encontrado: ${GREEN}v${PYTHON_VERSION}${NC}"

# Criar diretórios do projeto
mkdir -p input output
echo -e "  ${GREEN}✓${NC} Diretórios input/ e output/ criados"

# Criar ambiente virtual
ENV_DIR=venv
REQUIREMENTS=requirements.txt

if [ ! -d "$ENV_DIR" ]; then
    echo -e "  Criando ambiente virtual..."
    python3 -m venv "$ENV_DIR"
    echo -e "  ${GREEN}✓${NC} Ambiente virtual criado"
else
    echo -e "  ${GREEN}✓${NC} Ambiente virtual já existe"
fi

# Ativar ambiente virtual
source "$ENV_DIR/bin/activate"

# Atualizar pip
pip install --upgrade pip -q

# Instalar dependências
echo -e "  Instalando dependências..."
pip install -r "$REQUIREMENTS" -q
echo -e "  ${GREEN}✓${NC} Pillow instalado"

echo ""
echo -e "${GREEN}✓ Configuração concluída!${NC}"
echo ""
echo -e "Para usar:"
echo -e "  source venv/bin/activate"
echo -e "  python src/main.py --input input/icon.png"
echo ""
