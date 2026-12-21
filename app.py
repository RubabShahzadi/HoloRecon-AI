
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

from scipy.fft import fft2, ifft2, fftfreq
from skimage.metrics import (
    peak_signal_noise_ratio,
    structural_similarity
)

st.set_page_config(
    page_title="HoloRecon-AI",
    page_icon="🔬",
    layout="wide"
)

st.title("🔬 HoloRecon-AI")
st.subheader("Computational Digital Holography & 3D Reconstruction")

st.markdown("""
A simulation-based research prototype for phase-shifting
digital holography, complex-field recovery and numerical
3D amplitude visualization.
""")

st.sidebar.header("Simulation Settings")

wavelength = 633e-9
pixel_size = 8e-6

distance_mm = st.sidebar.slider(
    "Propagation distance (mm)", 5, 100, 30
)
distance = distance_mm * 1e-3

resolution = st.sidebar.selectbox(
    "Resolution", [128, 256, 512], index=1
)


def create_object(n):
    y, x = np.mgrid[-1:1:complex(n), -1:1:complex(n)]

    amplitude = (
        np.exp(-((x - 0.25)**2 + y**2) / 0.08)
        + 0.8 * np.exp(-((x + 0.3)**2 + y**2) / 0.12)
    )

    amplitude += 0.6 * ((x**2 + y**2) < 0.15)

    return amplitude / amplitude.max()


def propagate(field, z):
    n = field.shape[0]

    frequencies = fftfreq(n, d=pixel_size)
    FX, FY = np.meshgrid(frequencies, frequencies)

    k = 2 * np.pi / wavelength

    argument = 1 - (wavelength * FX)**2 - (wavelength * FY)**2

    transfer = np.zeros_like(argument, dtype=complex)
    valid = argument >= 0

    transfer[valid] = np.exp(
        1j * k * z * np.sqrt(argument[valid])
    )

    return ifft2(fft2(field) * transfer)


def phase_shift_holograms(field):
    phases = [0, np.pi / 2, np.pi, 3 * np.pi / 2]
    holograms = []

    for phase in phases:
        reference = np.exp(1j * phase)
        intensity = np.abs(field + reference)**2
        holograms.append(intensity)

    return holograms


def recover_complex_field(holograms):
    i0, i90, i180, i270 = holograms

    real_part = (i0 - i180) / 4
    imaginary_part = (i90 - i270) / 4

    return real_part + 1j * imaginary_part


def plot_image(image, title, cmap="gray"):
    fig, ax = plt.subplots(figsize=(5, 4))
    ax.imshow(image, cmap=cmap)
    ax.set_title(title)
    ax.axis("off")
    fig.tight_layout()
    return fig


st.divider()

if st.button("Generate & Reconstruct Hologram", type="primary"):

    with st.spinner("Simulating holographic reconstruction..."):

        # 1. Generate object field
        original = create_object(resolution)
        object_field = original.astype(complex)

        # 2. Forward optical propagation
        hologram_field = propagate(object_field, distance)

        # 3. Generate four phase-shifted holograms
        holograms = phase_shift_holograms(hologram_field)

        # 4. Recover complex optical field from intensity measurements
        recovered_field = recover_complex_field(holograms)

        # 5. Numerically reconstruct the object field
        reconstructed = propagate(recovered_field, -distance)

        reconstructed_amplitude = np.abs(reconstructed)
        reconstructed_phase = np.angle(reconstructed)

        reconstructed_amplitude /= (
            reconstructed_amplitude.max() + 1e-10
        )

        # 6. Quantitative evaluation
        psnr = peak_signal_noise_ratio(
            original,
            reconstructed_amplitude,
            data_range=1
        )

        ssim = structural_similarity(
            original,
            reconstructed_amplitude,
            data_range=1
        )

    st.success("Numerical reconstruction completed!")

    st.subheader("Holographic Reconstruction")

    c1, c2 = st.columns(2)

    with c1:
        st.pyplot(plot_image(original, "Original Object"))

    with c2:
        st.pyplot(
            plot_image(holograms[0], "Phase-Shifted Hologram")
        )

    c3, c4 = st.columns(2)

    with c3:
        st.pyplot(
            plot_image(
                reconstructed_amplitude,
                "Reconstructed Amplitude"
            )
        )

    with c4:
        st.pyplot(
            plot_image(
                reconstructed_phase,
                "Reconstructed Phase",
                "twilight"
            )
        )

    # 7. Four holographic measurements
    st.subheader("Four Phase-Shifted Measurements")

    cols = st.columns(4)

    for index, col in enumerate(cols):
        with col:
            st.pyplot(
                plot_image(
                    holograms[index],
                    f"Phase {index * 90}°"
                )
            )

    # 8. 3D amplitude visualization
    st.subheader("3D Reconstructed Amplitude")

    step = max(1, resolution // 64)

    y, x = np.mgrid[
        0:resolution:step,
        0:resolution:step
    ]

    fig = plt.figure(figsize=(10, 6))
    ax = fig.add_subplot(111, projection="3d")

    ax.plot_surface(
        x,
        y,
        reconstructed_amplitude[::step, ::step],
        cmap="viridis",
        edgecolor="none"
    )

    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Normalized Amplitude")
    ax.set_title("3D Reconstructed Object Surface")

    st.pyplot(fig)

    # 9. Performance metrics
    st.subheader("Reconstruction Quality")

    m1, m2 = st.columns(2)

    m1.metric("PSNR", f"{psnr:.2f} dB")
    m2.metric("SSIM", f"{ssim:.4f}")

    st.caption(
        "Results are from an ideal, noise-free synthetic "
        "phase-shifting holography simulation. "
        "They do not represent experimental optical measurements."
    )

else:
    st.info(
        "Adjust the simulation settings and click "
        "'Generate & Reconstruct Hologram' to begin."
    )
