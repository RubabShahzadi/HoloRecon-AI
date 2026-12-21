
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

from scipy.fft import fft2, ifft2, fftfreq
from skimage.metrics import peak_signal_noise_ratio, structural_similarity

st.set_page_config(
    page_title="HoloRecon-AI",
    page_icon="🔬",
    layout="wide"
)

st.title("HoloRecon-AI")
st.subheader("AI-Assisted Digital Hologram Reconstruction")

st.markdown("""
Explore computational digital holography through synthetic
hologram generation, numerical reconstruction and 3D visualization.
""")

# Simulation parameters
wavelength = 633e-9
pixel_size = 8e-6
distance = st.sidebar.slider(
    "Propagation distance (mm)", 5, 100, 30
) * 1e-3

resolution = st.sidebar.selectbox(
    "Image resolution", [128, 256, 512], index=1
)

def create_object(n):
    y, x = np.mgrid[-1:1:complex(n), -1:1:complex(n)]

    amplitude = (
        np.exp(-((x - 0.25)**2 + y**2) / 0.08)
        + 0.8 * np.exp(-((x + 0.3)**2 + y**2) / 0.12)
    )

    amplitude += 0.6 * (
        (x**2 + y**2) < 0.15
    )

    return amplitude / amplitude.max()

def propagate(field, z):
    n = field.shape[0]

    fx = fftfreq(n, d=pixel_size)
    fy = fftfreq(n, d=pixel_size)
    FX, FY = np.meshgrid(fx, fy)

    k = 2 * np.pi / wavelength

    argument = 1 - (wavelength * FX)**2 - (wavelength * FY)**2
    transfer = np.exp(
        1j * k * z * np.sqrt(np.maximum(argument, 0))
    )

    transfer[argument < 0] = 0

    return ifft2(fft2(field) * transfer)

def make_figure(image, title, cmap="gray"):
    fig, ax = plt.subplots(figsize=(5, 4))
    ax.imshow(image, cmap=cmap)
    ax.set_title(title)
    ax.axis("off")
    fig.tight_layout()
    return fig

# Generate synthetic object
if st.button("Generate and Reconstruct Hologram"):
    obj = create_object(resolution)

    # Simulate coherent illumination
    field = obj.astype(complex)

    # Forward propagation
    hologram_field = propagate(field, distance)
    hologram = np.abs(1 + hologram_field)**2

    # Numerical reconstruction
    reconstructed = propagate(
        hologram_field, -distance
    )

    amplitude = np.abs(reconstructed)
    phase = np.angle(reconstructed)

    # Normalize
    amplitude = amplitude / (amplitude.max() + 1e-10)

    # Quality evaluation
    psnr = peak_signal_noise_ratio(
        obj, amplitude, data_range=1
    )

    ssim = structural_similarity(
        obj, amplitude, data_range=1
    )

    st.success("Hologram reconstruction completed!")

    c1, c2 = st.columns(2)

    with c1:
        st.pyplot(make_figure(obj, "Original Object"))

    with c2:
        st.pyplot(make_figure(hologram, "Synthetic Hologram"))

    c3, c4 = st.columns(2)

    with c3:
        st.pyplot(make_figure(amplitude, "Reconstructed Amplitude"))

    with c4:
        st.pyplot(make_figure(phase, "Reconstructed Phase", "twilight"))

    # 3D visualization
    st.subheader("3D Amplitude Visualization")

    fig = plt.figure(figsize=(9, 6))
    ax = fig.add_subplot(111, projection="3d")

    step = max(1, resolution // 64)
    y, x = np.mgrid[0:resolution:step, 0:resolution:step]

    ax.plot_surface(
        x, y, amplitude[::step, ::step],
        cmap="viridis"
    )

    ax.set_title("Reconstructed 3D Amplitude Surface")
    st.pyplot(fig)

    st.subheader("Reconstruction Metrics")

    m1, m2 = st.columns(2)
    m1.metric("PSNR", f"{psnr:.2f} dB")
    m2.metric("SSIM", f"{ssim:.4f}")

else:
    st.info("Click the button to generate your first hologram.")
