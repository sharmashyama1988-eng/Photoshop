<div align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/a/af/Adobe_Photoshop_CC_icon.svg" width="120" alt="Photoshop Logo">
  <h1>✨ Adobe Photoshop 7.0 (Pre-Activated & Safe Edition) ✨</h1>
  <p><strong>A complete, classic, and pre-activated offline installer with custom debranding utilities.</strong></p>
</div>

---

## 🌟 Overview

Welcome to the ultimate repository for **Adobe Photoshop 7.0**! 

This repository provides you with the complete offline installer for the classic Adobe Photoshop 7.0. Whether you're a vintage software enthusiast, a developer looking into legacy installers, or just someone who prefers the lightning-fast performance of Photoshop 7.0—you are in the right place!

### 🛡️ 100% Safe & Secure
We prioritize your security. This installer is completely clean, free from any malware, adware, or background trackers. The files are the original untouched binaries combined with our custom setup packaging to ensure a seamless and **100% safe download**.

### 🔑 Pre-Activated & Ready to Use
No more hunting for serial keys or activation patches! This version has been fully integrated with a **Pre-Activated configuration** (`Abcpy.ini`). Just run the setup, install, and start editing right away without any activation prompts.

---

## 🚀 Key Features Include:

*   ✅ **Pre-Activated**: The installation is automatically registered. You skip the serial key page!
*   ✅ **Offline Installer**: Does not require an active internet connection to install.
*   ✅ **Lightweight & Fast**: Works flawlessly even on low-end PCs and modern Windows 10/11 machines.
*   ✅ **Debranding Utilities Included**: We've included custom Python scripts allowing you to extract, reverse engineer, and customize the installer (change icons, titles, strings, etc.).
*   ✅ **Clean & Tested**: Extensively tested to guarantee zero viruses.

---

## 🛠️ What's Inside?

Alongside the original `Setup.exe` and `.cab` archive files, this repo comes with a suite of developer utilities specifically engineered to safely extract and manipulate the installer:

- **`debrand.py`**: A specialized Python script designed to automatically hunt and replace internal 'Adobe' branding strings with your own custom names.
- **`replace_icon.py`**: A script to effortlessly inject custom `.ico` icons into your executables.
- **`ISCabVu.exe` & `i6comp.exe`**: Powerful legacy InstallShield Cabinet File extractors and compressors.
- **Data Configuration (`Abcpy.ini`)**: Contains the pre-filled license data for automatic pre-activation.

---

## 💻 System Requirements

Because this is a classic piece of software, it will run on practically *any* modern or older PC!
- **OS**: Windows XP / 7 / 8 / 10 / 11
- **RAM**: 128 MB (Yes, you read that right — 128 Megabytes!)
- **Storage**: ~300 MB of free hard disk space
- **Processor**: Pentium III or better

---

## 📥 Installation Guide

It is incredibly simple to install:

1. **Download the Release**: Navigate to the **Releases** page on the right side and download the provided ZIP file.
2. **Extract Files**: Unzip the downloaded folder to a location on your PC (e.g., your Desktop).
3. **Run Setup**: Double-click on `Setup.exe`.
4. **Follow the Prompts**: Click *Next* through the installer. Since it is **Pre-Activated**, you will not be asked for a product key.
5. **Launch & Enjoy**: Once finished, launch Photoshop 7.0 from your Start Menu and start creating!

*Note: If you want to use the included Python scripts, make sure you have Python 3.x installed on your system before running them.*

---

## 🔬 For Developers & Enthusiasts

If you want to customize the installer (Debranding), run the scripts in the following order:
1. Extract resources using the included InstallShield tools.
2. Run `python debrand.py` to overwrite text references in binary strings.
3. Run `python replace_icon.py` to update the executable branding.
4. Run `python final_sweep.py` for a final check of all directories.

---

## ⚠️ Disclaimer

Please read the following carefully:
- This repository is designed **strictly for educational, research, and backup purposes**.
- **Adobe Photoshop** is a registered trademark and copyrighted software belonging to Adobe Inc.
- We do not promote software piracy. This release is meant to preserve a classic, legacy piece of software architecture and demonstrate how InstallShield installers function and can be modified.
