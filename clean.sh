#!/bin/bash

# Icon Forge — Script de limpeza

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m'

echo -e "${CYAN}🧹 Limpando ambiente Icon Forge...${NC}"
echo ""

# Remover cache Python
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null
find . -type f -name "*.pyc" -delete 2>/dev/null
find . -type f -name "*.pyo" -delete 2>/dev/null
echo -e "  ${GREEN}✓${NC} Cache Python removido"

# Limpar pasta output
if [ "$1" == "--output" ] || [ "$1" == "--all" ]; then
    rm -rf output/*
    echo -e "  ${GREEN}✓${NC} Pasta output/ limpa"
fi

# Limpar logs
if [ "$1" == "--logs" ] || [ "$1" == "--all" ]; then
    rm -rf logs/*.log
    echo -e "  ${GREEN}✓${NC} Logs removidos"
fi

# Remover ambiente virtual
if [ "$1" == "--venv" ] || [ "$1" == "--all" ]; then
    rm -rf venv/
    echo -e "  ${YELLOW}⚠${NC} Ambiente virtual removido (execute ./setup.sh para recriar)"
fi

echo ""
echo -e "${GREEN}✓ Limpeza concluída!${NC}"
echo ""
echo -e "Opções:"
echo -e "  ./clean.sh              Limpar apenas cache Python"
echo -e "  ./clean.sh --output     Limpar cache + pasta output/"
echo -e "  ./clean.sh --logs       Limpar cache + logs"
echo -e "  ./clean.sh --venv       Limpar cache + ambiente virtual"
echo -e "  ./clean.sh --all        Limpar tudo (cache + output + logs + venv)"

