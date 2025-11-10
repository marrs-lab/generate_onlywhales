#!/bin/bash
# thx claude for the base script

# Colors for output
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}🧪 Running Backend Tests...${NC}\n"

if [[ -z "$VIRTUAL_ENV" ]]; then
    echo -e "${YELLOW}Virtual environment not detected${NC}"
    echo -e "${YELLOW}Attempting to activate .venv...${NC}\n"
    
    if [ -d ".venv" ]; then
        source .venv/bin/activate
        echo -e "${GREEN}Virtual environment activated${NC}\n"
    else
        echo -e "${RED}No .venv found. Please create one first:${NC}"
        echo -e "${RED}  python -m venv .venv${NC}"
        echo -e "${RED}  source .venv/bin/activate${NC}"
        echo -e "${RED}  pip install -r requirements.txt${NC}"
        python -m venv .venv
        source .venv/bin/activate
        pip install -r requirements.txt
    fi
fi

# Set test environment variables
export TESTING=true
export PYTHONPATH="${PYTHONPATH}:$(pwd)"

# Load test environment variables from .env.test
if [ -f ".env.test" ]; then
    echo -e "${BLUE}Loading test environment from .env.test${NC}\n"
    export $(grep -v '^#' .env.test | xargs)
else
    echo -e "${RED}No .env.test file found. Please create one for testing.${NC}"
    exit 1
fi

# Check if pytest is installed
if ! python -c "import pytest" 2>/dev/null; then
    echo -e "${RED} pytest not found. Installing dependencies...${NC}"
    pip install -r requirements.txt
fi

# Run pytest with coverage and detailed output
echo -e "${BLUE}Running tests...${NC}\n"

pytest tests/ \
    -v \
    --tb=short \
    --disable-warnings \
    --color=yes \
    -p no:cacheprovider

TEST_EXIT_CODE=$?

echo ""
if [ $TEST_EXIT_CODE -eq 0 ]; then
    echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${GREEN} All tests passed successfully!${NC}"
    echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
else
    echo -e "${RED}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${RED} Tests failed!${NC}"
    echo -e "${RED}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
fi

exit $TEST_EXIT_CODE