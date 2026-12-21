# HoloRecon-AI
### Computational Digital Holography & 3D Amplitude Reconstruction

**A simulation-based research prototype for phase-shifting digital holography, complex optical field recovery, and numerical image reconstruction.**

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Deployed-FF4B4B.svg)](https://streamlit.io/)
[![Scientific Computing](https://img.shields.io/badge/Scientific-Computing-orange.svg)](https://numpy.org/)
[![Status](https://img.shields.io/badge/Status-Research%20Prototype-success.svg)]()

**Live Demo:** https://holorecon-ai.streamlit.app/  
**GitHub Repository:** https://github.com/RubabShahzadi/HoloRecon-AI

---

## Overview

HoloRecon-AI is a computational imaging prototype developed to explore the fundamentals of digital holography and numerical optical field reconstruction.

The project simulates phase-shifting digital holography using four intensity measurements captured at different reference phase offsets. These measurements are used to recover the complex optical field, followed by numerical back-propagation using the Angular Spectrum Method.

The reconstructed optical field is visualized through amplitude maps, phase maps, and a 3D amplitude surface.

The prototype provides an interactive environment for exploring computational holography and understanding the relationship between holographic measurements and numerical reconstruction.

## Research Motivation

Digital holography enables the computational recovery of optical information from recorded interference patterns. It has applications in computational imaging, microscopy, optical metrology, and three-dimensional imaging.

This project explores a simplified simulation-based reconstruction pipeline, providing a foundation for further investigation into:

- Computational digital holography
- Phase-shifting interferometry
- Complex optical field recovery
- Numerical wave propagation
- 3D amplitude visualization
- Deep learning-assisted optical reconstruction (future research direction)

## Methodology

The prototype follows a phase-shifting holographic reconstruction pipeline.

### 1. Synthetic Object Generation

A synthetic complex optical field is generated to represent an object wave.

### 2. Angular Spectrum Propagation

The object field is numerically propagated using the Angular Spectrum Method to simulate optical wave propagation.

### 3. Four Phase-Shifted Measurements

Four holographic intensity measurements are simulated using reference phase offsets:

- 0°
- 90°
- 180°
- 270°

The intensity measurements represent interference between the object wave and reference wave.

### 4. Complex Field Recovery

The four intensity measurements are combined to recover the real and imaginary components of the complex optical field.

For the idealized unit-amplitude reference used in this simulation:

\[
\operatorname{Re}(U)=\frac{I_0-I_{180}}{4}
\]

\[
\operatorname{Im}(U)=\frac{I_{90}-I_{270}}{4}
\]

The recovered components are combined to obtain the complex field.

### 5. Numerical Reconstruction

The recovered field is back-propagated using the Angular Spectrum Method to obtain the reconstructed optical amplitude and phase.

### 6. Visualization and Evaluation

The application displays:

- Reconstructed amplitude
- Reconstructed phase
- Four phase-shifted holographic measurements
- 3D reconstructed amplitude surface
- PSNR (Peak Signal-to-Noise Ratio)
- SSIM (Structural Similarity Index)

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core implementation |
| NumPy | Numerical computation |
| SciPy | Scientific computing |
| Matplotlib | 2D and 3D visualization |
| scikit-image | Image quality evaluation |
| Streamlit | Interactive web application |

## Application Preview

The application provides interactive simulation settings and visualizes the reconstruction pipeline.

**Live Application:** https://holorecon-ai.streamlit.app/

## Experimental Results

The current prototype has been evaluated using an ideal, noise-free synthetic phase-shifting holography simulation.

| Evaluation Metric | Observed Result |
|---|---:|
| PSNR | 211.32 dB |
| SSIM | 1.0000 |

These values represent the current idealized simulation, not experimental optical measurements. Near-perfect reconstruction is expected under noise-free synthetic conditions.

## Limitations

This is an early-stage computational research prototype.

- The holographic measurements are synthetically generated.
- The simulation assumes idealized phase-shifting conditions.
- No physical optical hardware or experimental measurements are used.
- The current implementation does not include a trained deep learning model.
- The 3D visualization represents reconstructed amplitude, not experimentally recovered object depth.

## Future Research Directions

Potential extensions include:

- Introducing noise and measurement imperfections.
- Evaluating reconstruction robustness under different simulation conditions.
- Exploring CNN-based holographic reconstruction and enhancement.
- Comparing conventional numerical reconstruction with learning-based approaches.
- Investigating more advanced computational imaging techniques.

These are proposed extensions and are not implemented in the current version.

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/RubabShahzadi/HoloRecon-AI.git
cd HoloRecon-AI
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

Open the local application in your browser at:

```text
http://localhost:8501
```

## Research Relevance

This prototype explores computational techniques related to digital holography, optical field recovery, numerical reconstruction, and 3D imaging.

It provides a practical starting point for investigating computational imaging methods and their potential integration with machine learning approaches.

## Author

**Rubab Shahzadi**  
Computer Science Graduate | AI & Machine Learning Research

- GitHub: https://github.com/RubabShahzadi
- Live Project: https://holorecon-ai.streamlit.app/

---

*HoloRecon-AI is an independent simulation-based research prototype developed for exploring computational digital holography and numerical optical reconstruction.*
