# SPHY Neutrino Mass Audit & Cryptographic Validation Suite

Official verification repository for the **Phase-Sutured Soliton (SPHY)** absolute neutrino mass dataset and standalone analyzer. This suite provides transparent cryptographic auditing and visualization without exposing proprietary mathematical core operators.

---

## 🔬 Physics & Ontological Foundation

In the SPHY Gravitational Coherence framework, the neutrino is modeled not as a classical point particle, but as a subtle phase ripple within a continuous metric field. Rest mass ($m_{\nu}$) emerges via coupling to the universal feedback gain parameter $\Lambda_{\phi\alpha} \approx 221.73$.

### Black-Box Transfer Operator (IP Protected)

Energy-momentum transfer and effective dynamic mass are parametrized using an opaque SPHY transfer operator $\mathcal{K}_{\text{SPHY}}(E)$:

$$m_{\nu}^{\text{eff}}(E) = m_3^{(0)} \cdot \left[ 1 + \mathcal{K}_{\text{SPHY}}(E; \Lambda_{\phi\alpha}) \right]$$

Where:
* $m_3^{(0)} \approx 0.00336790 \text{ eV}/c^2$ is the extracted invariant rest mass.
* $\Lambda_{\phi\alpha} = \frac{\phi}{\alpha} \approx 221.7289$ represents the Áureo-Fine constant ($\phi$ is the Golden Ratio, $\alpha$ is the Fine-Structure Constant).

### Silicon Lattice Resonance Detection Mechanism

Direct detection occurs via harmonic phase resonance with free and valence electron states in standard Silicon ($\text{Si}$) semiconductor channels:

$$h \cdot \nu_{\nu} = \hbar \omega_{\text{Si}} \cdot \sin(\theta_{\text{phase}}) \implies \hbar \omega_{\text{plasma}} \approx \Delta E_{\text{gap}}$$

This coupling allows detection via statistical thermal noise modulations on conventional computer hardware without heavy liquid-scintillation infrastructure.

---

## 🔒 Cryptographic Validation (Chained SHA-512)

Dataset integrity is guaranteed using a sequential SHA-512 cryptographic chain (blockchain-style ledger). Each row payload incorporates the hash of the preceding block:

$$\text{Hash}_i = \text{SHA-512}\left( \text{Hash}_{i-1} \mathbin{\Vert} E_i \mathbin{\Vert} m_{i,\text{eV}} \mathbin{\Vert} m_{i,\text{kg}} \mathbin{\Vert} \Lambda_{\phi\alpha} \right)$$

* **Total Records Verified:** 500
* **Final Root Hash:** `42868cc7d201ad91bc998b65a1411d6b...`

---

## 📊 Summary of Extracted Dataset Metrics

| Parameter | Extracted / Verified Value |
| :--- | :--- |
| **Analyzed Data Format** | Apache Parquet (`sphy_mass_dataset.parquet`) |
| **Extracted Base SPHY Mass ($m_3$)** | `0.00336790 eV/c²` |
| **Energy Range ($E$)** | `0.10 GeV` to `5.00 GeV` |
| **Dynamic Mass Range** | `0.00333089 eV/c²` to `0.00339819 eV/c²` |
| **Planck Cosmological Bound** | `< 0.12000 eV/c²` (Compliant) |
| **Lambda-Phi-Alpha Constant** | `221.73` |

---

## 🛠️ System Requirements & Dependencies

To execute the analyzer tool and view the real-time Matplotlib dashboard, install Python 3.8+ along with the required libraries:

### Prerequisites
* Python 3.8 or higher

### Python Packages (`requirements.txt`)
```text
pandas>=1.5.0
pyarrow>=10.0.0
matplotlib>=3.5.0
numpy>=1.21.0
```

### Installation

Clone the repository and install dependencies:

```bash
git clone https://github.com/deywe/sphy_neutrino_mass.git
cd sphy_neutrino_mass
pip install -r requirements.txt
```

---

## 🚀 Execution & Verification

Run the dataset analyzer script to inspect telemetry, verify cryptographic integrity, print logs, and launch the interactive plot:

```bash
python sphy_parquet_analyzer.py
```

Expected output log:

```text
======================================================================
 SPHY PARQUET DATASET ANALYZER & PLOT RECONSTRUCTOR
======================================================================
[*] Parquet dataset successfully loaded: sphy_mass_dataset.parquet

--- CRYPTOGRAPHIC SHA-512 CHAIN INTEGRITY CHECK ---
[✔] SHA-512 Chain Verification SUCCESSFUL! Data is authentic.
[*] Root Hash: 42868cc7d201ad91bc998b65a1411d6b...

======================================================================
 GENERATED RESULTS & DATA SUMMARY
======================================================================
[*] Total Records Analyzed: 500
[*] Base SPHY Mass (m3) Extracted: 0.00336790 eV/c2
[*] Energy Range: 0.10 GeV to 5.00 GeV
[*] Dynamic Mass Range: 0.00333089 eV/c2 to 0.00339819 eV/c2
[*] Lambda_Phi_Alpha Constant: 221.73
----------------------------------------------------------------------
[*] Plot saved successfully as: sphy_mass_calculation_from_parquet.png
[*] Opening interactive Matplotlib viewer...
```

---

## 📁 Repository Structure

```text
.
├── img/
│   └── sphy_mass_calculation_from_parquet.png  # Generated plot artifact
├── sphy_mass_dataset.parquet                    # Cryptographically chained Parquet dataset
├── sphy_parquet_analyzer.py                     # Independent audit & visualization script
├── sphy_neutrino_mass_proof.PDF                 # Formal LaTeX research paper
├── requirements.txt                             # Python dependencies
└── README.md                                    # Repository documentation
```

---

## ✍️ Author & Signature

**Principal Investigator:**  
**Deywe Okabe**  
*Harpia Quantum Deeptech Black Swan Research*  
*SPHY Project — Gravitational Coherence & Phase Wavelet Mechanics*
