#!/usr/bin/env bash
#SBATCH -A naiss2025-22-81 -p alvis   
#SBATCH --gpus-per-node=A100:4
#SBATCH -t 45:00:00
#SBATCH --output=my_log_main_test.out    # Standard output (stdout)
#SBATCH --error=my_log_main_test.err      # Error messages (stderr)

moduel purge
module load GCCcore/12.3.0
module load CUDA/12.1.1 
module load Python/3.11.3-GCCcore-12.3.0
module load CMake/3.26.3-GCCcore-12.3.0 
module load PyTorch-bundle/2.1.2-foss-2023a-CUDA-12.1.1
source my_env/bin/activate

# torchrun --nproc_per_node=4 train_SemanticKitti.py --eq --fdim 64 --kanchor 4

python -u train_SemanticKitti.py --eq --fdim 64 --kanchor 4


# python -u train_SemanticKitti.py --eq --fdim 64 --kanchor 4 -l Log_yyyy-mm-dd_hh-mm-ss