#!/bin/bash
set -e

echo "=================================================="
echo "Portfolio Risk Analyzer - WSL2 Setup"
echo "=================================================="
echo ""

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

# Function to print section headers
print_step() {
    echo -e "${BLUE}[$1] $2${NC}"
}

# Function to print success
print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

# Function to print error
print_error() {
    echo -e "${RED}✗ $1${NC}"
}

# Step 1: Update system
print_step "1/12" "Updating system packages..."
sudo apt update
sudo apt upgrade -y
print_success "System updated"
echo ""

# Step 2: Install development tools
print_step "2/12" "Installing build tools..."
sudo apt install -y build-essential git wget curl software-properties-common
print_success "Build tools installed"
echo ""

# Step 3: Install NVIDIA CUDA Toolkit
print_step "3/12" "Installing NVIDIA CUDA Toolkit..."
sudo apt install -y nvidia-cuda-toolkit
print_success "CUDA installed"
echo "Verifying CUDA..."
nvcc --version | head -3
echo ""

# Step 4: Check if Miniconda already exists
print_step "4/12" "Installing Miniconda..."
if [ -d "$HOME/miniconda3" ]; then
    print_success "Miniconda already installed at $HOME/miniconda3"
else
    print_success "Downloading Miniconda..."
    wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh -O /tmp/miniconda.sh 2>&1
    
    print_success "Installing Miniconda..."
    bash /tmp/miniconda.sh -b -p $HOME/miniconda3 2>&1
    
    print_success "Cleaning up installer..."
    rm /tmp/miniconda.sh
fi
echo ""

# Step 5: Initialize conda for bash
print_step "5/12" "Initializing conda..."
if grep -q "conda initialize" ~/.bashrc; then
    print_success "Conda already initialized in ~/.bashrc"
else
    print_success "Initializing conda in ~/.bashrc..."
    $HOME/miniconda3/bin/conda init bash > /dev/null 2>&1
fi

# Source bashrc to apply conda initialization
source $HOME/.bashrc

# Verify conda command works
if conda --version > /dev/null 2>&1; then
    print_success "Conda initialized and working"
else
    print_error "Conda not working, trying manual activation..."
    export PATH="$HOME/miniconda3/bin:$PATH"
    source $HOME/.bashrc
fi
echo ""

# Step 6: Create project directory structure
print_step "6/12" "Creating project directory structure..."
mkdir -p ~/projects/portfolio_risk_analyzer
cd ~/projects/portfolio_risk_analyzer
print_success "Created ~/projects/portfolio_risk_analyzer"

# Create all subdirectories
mkdir -p config
mkdir -p data/{raw,processed,models,results}
mkdir -p src/{data,features,models,risk,alerts,visualization,parallel,utils}
mkdir -p notebooks
mkdir -p tests
mkdir -p scripts
mkdir -p logs
mkdir -p results
mkdir -p docs

# Create __init__.py files
touch config/__init__.py
touch src/__init__.py
touch src/data/__init__.py
touch src/features/__init__.py
touch src/models/__init__.py
touch src/risk/__init__.py
touch src/alerts/__init__.py
touch src/visualization/__init__.py
touch src/parallel/__init__.py
touch src/utils/__init__.py
touch tests/__init__.py

print_success "Project structure created"
echo ""

# Step 7: Create requirements.txt
print_step "7/12" "Creating requirements.txt..."
cat > requirements.txt << 'REQUIREMENTS_EOF'
# Core ML/Data
torch==2.1.1
numpy==1.24.3
pandas==2.0.2
scikit-learn==1.3.0
scipy==1.11.1
matplotlib==3.7.1
seaborn==0.12.2
plotly==5.14.0

# Data Fetching
finnhub-python==1.3.10
yfinance==0.2.28
requests==2.31.0
aiohttp==3.8.4

# Parallelism & HPC
mpi4py==3.1.4
numba==0.57.1

# Utilities
python-dotenv==1.0.0
pyyaml==6.0
colorama==0.4.6
tqdm==4.66.1
pytest==7.4.0

# Development
jupyter==1.0.0
ipython==8.14.0
black==23.7.0
pylint==2.17.5
mypy==1.4.1
REQUIREMENTS_EOF
print_success "requirements.txt created"
echo ""

# Step 8: Create conda environment
print_step "8/12" "Creating Python 3.11 environment..."

# Check if environment already exists
if conda env list | grep -q "portfolio_hpc"; then
    print_success "Environment 'portfolio_hpc' already exists"
    print_success "Removing old environment..."
    conda env remove -n portfolio_hpc -y > /dev/null 2>&1
fi

# Create new environment
print_success "Creating new environment..."
conda create -n portfolio_hpc python=3.11 -y > /dev/null 2>&1
print_success "Environment created"
echo ""

# Step 9: Get the full path to Python in the new environment
print_step "9/12" "Installing PyTorch with CUDA support..."

# Get the python executable path from the environment
CONDA_PYTHON="$HOME/miniconda3/envs/portfolio_hpc/bin/python"
CONDA_PIP="$HOME/miniconda3/envs/portfolio_hpc/bin/pip"

# Verify the paths exist
if [ -f "$CONDA_PYTHON" ]; then
    print_success "Found Python in conda environment"
else
    print_error "Python not found in environment"
    exit 1
fi

# Upgrade pip first
print_success "Upgrading pip..."
$CONDA_PIP install --upgrade pip

# Install PyTorch with CUDA
print_success "Installing PyTorch..."
$CONDA_PIP install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121

print_success "PyTorch installed"
echo ""

# Step 10: Install all Python packages
print_step "10/12" "Installing all Python packages..."
print_success "Installing from requirements.txt..."
$CONDA_PIP install -r requirements.txt
print_success "All packages installed"
echo ""

# Step 11: Install OpenMPI
print_step "11/12" "Installing OpenMPI..."
sudo apt install -y openmpi-bin libopenmpi-dev > /dev/null 2>&1
print_success "OpenMPI installed"

# Install mpi4py in conda environment
print_success "Installing mpi4py..."
$CONDA_PIP install mpi4py
print_success "mpi4py installed"
echo ""

# Step 12: Create .env file
print_step "12/12" "Creating .env configuration file..."
cat > .env << 'ENV_EOF'
# API Keys
FINNHUB_API_KEY=pk_free_XXXXXXXXXXXXXXXXX

# Data Paths
DATA_RAW_PATH=./data/raw
DATA_PROCESSED_PATH=./data/processed
DATA_MODELS_PATH=./data/models
DATA_RESULTS_PATH=./data/results

# Model Parameters
HIDDEN_SIZE=64
NUM_LAYERS=2
BATCH_SIZE=32
LEARNING_RATE=0.001
EPOCHS=20

# Portfolio
STOCKS=AAPL,GOOGL,MSFT,AMZN,TSLA
LOOKBACK_WINDOW=20
SIMULATION_RUNS=1000

# Performance
USE_GPU=true
NUM_WORKERS=4
MIXED_PRECISION=true

# Alerts
ALERT_ANOMALY_THRESHOLD=0.05
ALERT_VOLATILITY_THRESHOLD=0.03
ALERT_VAR_THRESHOLD=0.95

# Logging
LOG_LEVEL=INFO
LOG_PATH=./logs
ENV_EOF

print_success ".env file created"
echo ""

# VERIFICATION SECTION
echo -e "${GREEN}=================================================="
echo "VERIFICATION & TESTING"
echo "==================================================${NC}"
echo ""

print_step "V1" "Python version..."
$CONDA_PYTHON --version

print_step "V2" "CUDA version..."
nvcc --version | grep release

print_step "V3" "Checking GPU support..."
$CONDA_PYTHON -c "import torch; print(f'GPU Available: {torch.cuda.is_available()}'); print(f'GPU Device: {torch.cuda.get_device_name(0) if torch.cuda.is_available() else \"N/A\"}')" || print_error "GPU check failed"

print_step "V4" "MPI version..."
mpirun --version | head -1

print_step "V5" "Conda environment..."
conda info --envs | grep portfolio_hpc

echo ""
echo -e "${GREEN}=================================================="
echo "SETUP COMPLETE! ✅"
echo "==================================================${NC}"
echo ""

echo "📁 Project location: ~/projects/portfolio_risk_analyzer"
echo ""

echo "📝 Next Steps:"
echo "1. Edit .env file and add your Finnhub API key:"
echo "   nano ~/projects/portfolio_risk_analyzer/.env"
echo "   Replace: pk_free_XXXXXXXXXXXXXXXXX with your actual key"
echo ""

echo "2. Activate conda environment:"
echo "   conda activate portfolio_hpc"
echo ""

echo "3. Navigate to project:"
echo "   cd ~/projects/portfolio_risk_analyzer"
echo ""

echo "4. Verify everything works:"
echo "   conda activate portfolio_hpc"
echo "   python test_setup.py"
echo ""

echo "5. Run main pipeline:"
echo "   conda activate portfolio_hpc"
echo "   python main.py"
echo ""

echo -e "${GREEN}Ready to build! 🚀${NC}"
echo ""
