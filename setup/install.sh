#!/bin/bash
# One-command setup for the CDP Learning Platform
set -e

echo "=== CDP Learning Platform Setup ==="
echo ""

# ------- Python Setup -------

# Check Python version
if ! command -v python3 &> /dev/null; then
    echo "ERROR: python3 is not installed. Please install Python 3.10+."
    exit 1
fi

python_version=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
echo "Python version: $python_version"

# Verify Python >= 3.10
python3 -c "
import sys
if sys.version_info < (3, 10):
    print('ERROR: Python 3.10+ is required. Found:', sys.version)
    sys.exit(1)
"

# Create virtual environment
echo ""
echo "Creating Python virtual environment..."
python3 -m venv .venv
source .venv/bin/activate

# Upgrade pip
pip install --upgrade pip --quiet

# Install Python dependencies
echo "Installing Python dependencies..."
pip install -e ".[dev]" --quiet

# ------- Node.js Setup -------

echo ""
echo "Checking Node.js..."

if ! command -v node &> /dev/null; then
    echo "ERROR: node is not installed. Please install Node.js 22+."
    exit 1
fi

node_version=$(node -v)
echo "Node.js version: $node_version"

# Verify Node.js >= 22
node -e "
const major = parseInt(process.version.slice(1).split('.')[0], 10);
if (major < 22) {
    console.error('ERROR: Node.js 22+ is required. Found:', process.version);
    process.exit(1);
}
"

if ! command -v npm &> /dev/null; then
    echo "ERROR: npm is not installed."
    exit 1
fi

echo "Installing Node.js dependencies..."
npm install --silent

# ------- Environment Config -------

# Create .env from template if not exists
if [ ! -f .env ]; then
    cp setup/.env.example .env
    echo ""
    echo "Created .env file from template."
    echo "IMPORTANT: Edit .env and add your CDP API keys from https://portal.cdp.coinbase.com/"
else
    echo ".env file already exists, skipping."
fi

echo ""

# ------- Verification -------

echo "Verifying package installations..."

# Check that core packages are importable (no API keys needed)
python3 -c "import cdp; import dotenv; print('  Python packages: OK')" 2>/dev/null || echo "  WARNING: Python packages may not be installed correctly"
node -e "require('@coinbase/cdp-sdk'); console.log('  Node packages: OK')" 2>/dev/null || echo "  WARNING: Node packages may not be installed correctly"

echo ""
echo "=== Setup complete! ==="
echo ""
echo "Next steps:"
echo "  1. Edit .env with your CDP API keys (from https://portal.cdp.coinbase.com/)"
echo "  2. Activate the virtual environment: source .venv/bin/activate"
echo "  3. Verify your API connection:"
echo "       python setup/verify.py"
echo "       npx tsx setup/verify.ts"
echo "  4. Start with lesson 00: open lessons/00-setup/README.md"
