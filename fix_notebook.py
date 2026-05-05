import json

notebook = {
    "cells": [
        {
            "cell_type": "markdown",
            "metadata": {"id": "header"},
            "source": [
                "# **Applio - Voice Cloning (Local-Only Version)**\n",
                "This notebook is optimized for **Google Colab T4 GPU** and configured for a clean, local-only experience.\n",
                "\n",
                "### **Instructions:**\n",
                "1. **Upload your dataset**: Drag and drop your audio files (zip, wav, mp3, flac) directly into the file explorer on the left (the `/content/` folder).\n",
                "2. **Run the Setup**: Execute the 'Setup Applio' cell below.\n",
                "3. **Organize Data**: Run the 'Move Uploaded Dataset' cell to move your files to the correct folder.\n",
                "4. **Start Applio**: Run the 'Start Server' cell and click the Gradio public link.\n",
                "\n",
                "### **Recommended Training Settings (Gradio UI):**\n",
                "- **Pitch Extraction**: `rmvpe`\n",
                "- **Sample Rate**: `40k` or `48k` (both stable on T4)\n",
                "- **Batch Size**: `8` or `12` (optimized for T4 GPU VRAM)\n",
                "- **GPU ID**: `0` (T4 GPU)\n",
                "\n",
                "---"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {"id": "install_header"},
            "source": [
                "### **1. Setup Applio**\n",
                "This will clone the repository and install all necessary dependencies. It takes about 3-5 minutes."
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {"id": "setup_runtime"},
            "outputs": [],
            "source": [
                "# @title Setup runtime environment\n",
                "import os\n",
                "from IPython.display import clear_output\n",
                "\n",
                "REPO_URL = \"https://github.com/IAHispano/Applio\"\n",
                "REPO_NAME = \"Applio\"\n",
                "BRANCH = \"3.6.2\" # Latest stable version\n",
                "\n",
                "%cd /content\n",
                "if not os.path.exists(REPO_NAME):\n",
                "    print(\"Cloning Applio...\")\n",
                "    !git clone {REPO_URL} --branch {BRANCH} --single-branch\n",
                "\n",
                "%cd {REPO_NAME}\n",
                "\n",
                "print(\"Installing system dependencies...\")\n",
                "!apt update -y\n",
                "!apt install -y ffmpeg portaudio19-dev\n",
                "\n",
                "print(\"Installing python dependencies (this may take a few minutes)...\")\n",
                "!pip install --upgrade pip\n",
                "!pip install --no-cache-dir -r requirements.txt --extra-index-url https://download.pytorch.org/whl/cu121\n",
                "!pip install --no-cache-dir regex wget resampy torchcrepe jupyter-ui-poll\n",
                "\n",
                "print(\"Downloading prerequisites...\")\n",
                "!python core.py \"prerequisites\" --models \"True\" --pretraineds_hifigan \"True\"\n",
                "\n",
                "clear_output()\n",
                "print(\"✅ Setup Complete!\")"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {"id": "dataset_header"},
            "source": [
                "### **2. Organize Dataset**\n",
                "Upload your audio files or a zip file to `/content/` first, then run this cell."
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {"id": "dataset_helper"},
            "outputs": [],
            "source": [
                "# @title Move Uploaded Dataset\n",
                "import os\n",
                "import shutil\n",
                "from pathlib import Path\n",
                "\n",
                "DATASET_DIR = \"/content/Applio/datasets\"\n",
                "UPLOAD_DIR = \"/content\"\n",
                "\n",
                "os.makedirs(DATASET_DIR, exist_ok=True)\n",
                "\n",
                "extensions = (\".zip\", \".wav\", \".mp3\", \".flac\", \".ogg\")\n",
                "moved_files = []\n",
                "\n",
                "for file in os.listdir(UPLOAD_DIR):\n",
                "    if file.endswith(extensions):\n",
                "        src = os.path.join(UPLOAD_DIR, file)\n",
                "        dst = os.path.join(DATASET_DIR, file)\n",
                "        shutil.move(src, dst)\n",
                "        moved_files.append(file)\n",
                "\n",
                "if moved_files:\n",
                "    print(f\"✅ Successfully moved {len(moved_files)} files to {DATASET_DIR}:\")\n",
                "    for f in moved_files: print(f\" - {f}\")\n",
                "else:\n",
                "    print(\"❌ No dataset files (.zip, .wav, .mp3, etc.) found in /content/.\")\n",
                "    print(\"Please upload your files directly to the root of the file explorer.\")"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {"id": "start_header"},
            "source": [
                "### **3. Start Applio UI**\n",
                "Run this cell and click the **Gradio Live Link** that appears below."
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {"id": "start_server"},
            "outputs": [],
            "source": [
                "# @title Launch Server\n",
                "%cd /content/Applio\n",
                "!python app.py --share --listen --client"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {"id": "export_info"},
            "source": [
                "### **Note on Exporting**\n",
                "Once training is finished, your final `.pth` model and `.index` file will be located in:\n",
                "`/content/Applio/export/`\n",
                "\n",
                "You can download them manually from the Colab file explorer."
            ]
        }
    ],
    "metadata": {
        "accelerator": "GPU",
        "colab": {
            "provenance": [],
            "gpuType": "T4"
        },
        "kernelspec": {
            "display_name": "Python 3",
            "name": "python3"
        },
        "language_info": {
            "name": "python"
        }
    },
    "nbformat": 4,
    "nbformat_minor": 0
}

with open('Applio_Colab.ipynb', 'w') as f:
    json.dump(notebook, f, indent=2)
