# Project Setup Instructions

This document explains how to set up the Jupyter Notebook project using **Python** and **Visual Studio Code (VS Code)**.

---

## 1. Install Python

1. Download Python from the official website:
   https://www.python.org/downloads/
2. Run the installer.
3. **Important:** Check the option **"Add Python to PATH"** before clicking **Install**.
4. Finish the installation.
5. Verify the installation by opening a terminal and running:
   ```bash
   python --version
   ```

---

## 2. Install Visual Studio Code (VS Code)

1. Download VS Code from:
   https://code.visualstudio.com/
2. Install it using the default settings.
3. Open VS Code after installation.
4. (Recommended) Install the following extensions from the Extensions Marketplace:
   - **Python** (by Microsoft)
   - **Jupyter** (by Microsoft)

---

## 3. Open the Project Folder in VS Code

1. Open **VS Code**.
2. Click **File → Open Folder**.
3. Select the project folder and click **Open**.

---

## 4. Install Project Dependencies

1. Open the integrated terminal in VS Code:
   - **Windows / Linux:** `Ctrl + ``
   - **macOS:** `Cmd + ``
2. Ensure the terminal is opened in the project root directory (the folder containing `requirements.txt`).
3. Run the following command to install the required packages:
   ```bash
   python -m pip install -r requirements.txt
   ```

---

## 5. Run the Jupyter Notebook

1. Open any `.ipynb` file in the project.
2. Select the Python interpreter if prompted.
3. Run the notebook cells to start working with the project.

---

Setup is complete. You are now ready to use the Jupyter Notebook project.

