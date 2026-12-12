<div align="center">

# Microfluidic Coagulation Sensor

### From microfluidic transport to electrical sensing and signal analysis

![COMSOL](https://img.shields.io/badge/COMSOL-Fluid%20Dynamics-145DA0) ![Gmsh](https://img.shields.io/badge/Gmsh-3D%20Geometry-526D82) ![Python](https://img.shields.io/badge/Python-Numerical%20Modeling-3776AB) ![FEM](https://img.shields.io/badge/FEM-Electrostatics-008577)

<img src="assets/velocity.png" alt="Original COMSOL velocity magnitude result for the serpentine microchannel" width="660">

**Harshitha Umesh · Northeastern University · EECE 5698 Biomedical Microsystems · Fall 2026**

[Technical report](docs/Final_IEEE_Report.pdf) · [Presentation](docs/Final_Presentation.pptx) · [3D CAD geometry](geometry/Integrated_7_Domain_Chip.step) · [Run analysis](#reproduce-selected-results)

</div>

## Overview

How can a microfluidic chip translate changes in flowing plasma into electrical signals that help monitor coagulation? This individual graduate engineering project investigates a published solid–liquid triboelectric nanogenerator (SL-TENG) sensor using computational transport, three-dimensional electrostatic finite elements, and calibrated transient electrical modeling. The design is a literature-based reconstruction of Lin et al. (2026), not a newly invented or fabricated device.

The project extends an original literature-review and illustrative-signal proposal into a numerical investigation of laminar flow, pressure, tracer mixing, electrode coupling, concentration-dependent voltage responses and digital endpoint detection.

## Engineering workflow

```mermaid
flowchart LR
    A[Published microfluidic architecture] --> B[COMSOL fluid transport]
    A --> C[Gmsh 3D integrated geometry]
    C --> D[Python electrostatic FEM]
    D --> E[Calibrated two-channel circuit]
    F[Digitized published waveforms] --> E
    E --> G[Stabilization detection]
    H[Published assay times] --> I[Separate empirical timing regression]
    G --> J[Quantitative comparison]
    I --> J
    B --> J
```

The fluidic and electrical models are separate computational representations, not a fully coupled biochemical simulation.

## Results at a glance

| Fluid transport | Electrical modeling | Performance analysis |
|:--|:--|:--|
| **95.42%** computed tracer mixing index | **7** integrated solid domains | **0.651 / 1.192 mV** calibrated voltage RMSE (APTT / PT) |
| **4.599 kPa** pressure drop at assumed 20 µL/min total flow | **6,287,313** tetrahedra in high-resolution mesh | **1.164 / 0.664 s** held-out empirical timing RMSE |
| **0.768%** pressure mesh variation | **1.916%** maximum capacitance mesh variation | **5.384 / 3.482 s** CH2 scan-time endpoint RMSE |

These metrics quantify different tasks; none establishes clinical accuracy.

## Simulation gallery

### 01 — Microfluidic transport

<table><tr><td width="50%"><img src="assets/velocity.png" alt="Velocity distribution"><br><b>Velocity magnitude</b></td><td width="50%"><img src="assets/pressure.png" alt="Pressure distribution"><br><b>Pressure distribution</b></td></tr><tr><td><img src="assets/concentration.png" alt="Tracer concentration"><br><b>Concentration transport</b></td><td><img src="assets/shear.png" alt="Flat-wall shear stress"><br><b>Wall shear stress</b></td></tr></table>

The nominal 300 × 100 µm channel supports laminar flow (Re ≈ 1.042–2.083 at assumed total flows of 20–40 µL/min). The computed outlet mean tracer concentration is 0.49706 mol/m³ versus an ideal 0.5 mol/m³. The 95.42% mixing index uses the archived normalized mean-square deviation of 0.0021020; tracer overshoots and the unavailable full native COMSOL expression limit stronger interpretation.

### 02 — Integrated geometry and electrostatic FEM

<table><tr><td width="50%"><img src="assets/integrated_chip.png" alt="Integrated chip CAD"><br><b>Seven-domain CAD</b></td><td width="50%"><img src="assets/electrical_mesh.png" alt="Electrical tetrahedral mesh"><br><b>Electrical FEM mesh</b></td></tr></table>

![Potential and electrical field](assets/electrical_fields.png)

The integrated chip contains fluid, two copper sensing electrodes, two grounded inlet structures and two PMMA plates. The STEP reimport preserved all seven solid volumes. The channel-only COMSOL fluid domain (10.9956 µL) differs from the port-inclusive electrical domain (13.2245 µL).

Extracted Maxwell capacitance matrix, in pF:

```text
[ 0.134114  -0.074213 ]
[-0.074213   0.109378 ]
```

The FEM uses numerical unit-voltage excitations to extract coupling; these are not applied sensing voltages. Relative permittivities of 80 (fluid) and 3 (PMMA) are model assumptions.

### 03 — Transient voltage and timing

![Representative calibrated waveforms](analysis/figures/07_selected_waveforms.png)

Representative APTT and PT cases use the recorded final calibration parameters and digitized reference data. The effective circuit assumes 10 GΩ and 50 pF per channel; onset and time constants are condition-specific estimates. The transient comparison is a calibration check, not a held-out prediction.

![Empirical clotting time comparison](assets/timing.png)

The separate empirical regression uses `T = T0 + k/p`, where `p` is plasma fraction. Its interior-test errors are reproduced by fitting the lowest and highest concentrations and testing the remaining two APTT or four PT conditions.

![CH2 endpoint comparison](assets/endpoints.png)

| RMSE metric | APTT | PT |
|:--|--:|--:|
| Calibrated voltage (mV) | 0.651 | 1.192 |
| Inferred source current (pA) | 0.0719 | 0.1028 |
| Empirical timing, full fit (s) | 0.683 | 0.492 |
| Empirical timing, interior test (s) | 1.164 | 0.664 |
| CH2 stabilization endpoint (s) | 5.384 | 3.482 |

The inferred current is not directly measured. CH2 endpoints are referenced to acquisition start rather than observed mixing initiation. Signal stabilization alone does not establish clot formation.

## Reproduce selected results

The included scripts are a runnable subset of the project, not the complete original COMSOL or electrical FEM solver pipeline. From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate  # macOS / Linux
python -m pip install -r requirements.txt
python analysis/verify_timing.py
python analysis/make_waveforms.py
```

Expected timing verification output (rounded):

```text
APTT endpoint-trained interior-test RMSE (s): 1.163567
PT endpoint-trained interior-test RMSE (s): 0.664348
```

The second script regenerates the representative two-panel voltage comparison in `analysis/figures/`. It does not recompute the reported aggregate waveform RMSEs or solve the full 3D FEM. CSV inputs are digitized reference data and derived plateau estimates, not patient-level raw measurements.

## Repository layout

```text
assets/          Original simulation images and comparison charts
analysis/        Timing verification and representative waveform scripts
  data/          Digitized reference waveforms and plateau estimates
  figures/       Representative calibrated voltage comparison
geometry/        Verified seven-domain STEP geometry (mm)
docs/            Final IEEE report and presentation
requirements.txt Python dependencies
```

## Design insight and limitations

The shallow rectangular-channel scaling `Rh ∝ μL/(wh³)` suggests that increasing channel depth from 100 to 120 µm could reduce hydraulic resistance by approximately 42% at fixed width, length and viscosity. This is an analytical estimate, not a simulated modified chip; the implications for volume, mixing and sensing remain to be evaluated.

Important limitations include unknown interfacial charge-generation physics and instrument impedance, digitized rather than synchronized raw experimental waveforms, a passive tracer rather than coagulation kinetics, and no independent second-solver electrical verification. No device fabrication, blood experiments, clinical validation or diagnostic claims are made.

## References and attribution

- Lin et al., *A viscosity-induced voltage response microfluidic triboelectric sensor for real-time monitoring of blood coagulation*, Microchimica Acta 193, 325 (2026). [DOI](https://doi.org/10.1007/s00604-026-08044-0). Reference architecture, experimental waveform and timing data.
- Li et al., *Point-of-care blood coagulation assay enabled by printed circuit board-based digital microfluidics*, Lab on a Chip 22, 709–716 (2022). [DOI](https://doi.org/10.1039/D1LC00981H).
- Ham et al., *Microfluidic thrombosis analysis system: possibilities and limitations*, Micro and Nano Systems Letters 11, 17 (2023). [DOI](https://doi.org/10.1186/s40486-023-00185-8).

Project report, original simulation images and computational reconstruction are attributed to Harshitha Umesh. Published device illustrations and reference data retain their source attribution and applicable rights; see the report captions. No blanket license is granted for third-party material. This repository is for academic and engineering portfolio purposes, not medical use.
