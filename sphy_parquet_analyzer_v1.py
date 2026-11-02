import pandas as pd
import hashlib
import matplotlib.pyplot as plt

def main():
    print("=" * 70)
    print(" SPHY PARQUET DATASET ANALYZER & PLOT RECONSTRUCTOR")
    print("=" * 70)

    # 1. Load Parquet Dataset
    dataset_file = "sphy_mass_dataset.parquet"
    try:
        df = pd.read_parquet(dataset_file)
        print(f"[*] Parquet dataset successfully loaded: {dataset_file}")
    except Exception as e:
        print(f"[!] Error loading Parquet file: {e}")
        return

    # 2. Validate Chained SHA-512 Integrity
    print("\n--- CRYPTOGRAPHIC SHA-512 CHAIN INTEGRITY CHECK ---")
    previous_hash = "0" * 128
    is_valid = True

    for idx, row in df.iterrows():
        data_payload = f"{previous_hash}|{row['energy_gev']:.6f}|{row['dynamic_mass_ev']:.8f}|{row['dynamic_mass_kg']:.12e}|{row['lambda_phi_alpha']:.6f}"
        computed_hash = hashlib.sha512(data_payload.encode('utf-8')).hexdigest()
        
        if computed_hash != row['chained_sha512']:
            print(f"[!] INTEGRITY ERROR at record index {idx}!")
            is_valid = False
            break
        previous_hash = computed_hash

    if is_valid:
        print("[✔] SHA-512 Chain Verification SUCCESSFUL! Data is authentic.")
        print(f"[*] Root Hash: {df['chained_sha512'].iloc[-1][:32]}...")
    else:
        print("[✘] SHA-512 Verification FAILED! Tampering detected.")

    # 3. Extract parameters directly from dataset without mathematical modifications
    m3_sphy_ev = df['dynamic_mass_ev'].iloc[0]
    m3_sphy_ev_fixed = m3_sphy_ev 

    # Imprimindo os resultados gerados no log/console
    print("\n" + "=" * 70)
    print(" GENERATED RESULTS & DATA SUMMARY")
    print("=" * 70)
    print(f"[*] Total Records Analyzed: {len(df)}")
    print(f"[*] Base SPHY Mass (m3) Extracted: {m3_sphy_ev:.8f} eV/c2")
    print(f"[*] Energy Range: {df['energy_gev'].min():.2f} GeV to {df['energy_gev'].max():.2f} GeV")
    print(f"[*] Dynamic Mass Range: {df['dynamic_mass_ev'].min():.8f} eV/c2 to {df['dynamic_mass_ev'].max():.8f} eV/c2")
    print(f"[*] Lambda_Phi_Alpha Constant: {df['lambda_phi_alpha'].iloc[0]:.2f}")
    print("-" * 70)

    # 4. Generate Identical Mass Distribution Plot & Open Viewer
    plt.figure(figsize=(10, 5))
    plt.axhline(y=m3_sphy_ev_fixed, color='crimson', linestyle='-', linewidth=2, label=f'SPHY Mass m3 = {m3_sphy_ev_fixed:.5f} eV/c2')
    plt.plot(df['energy_gev'], df['dynamic_mass_ev'], color='darkblue', linestyle='--', alpha=0.7, label='Dynamic Effective Mass under Energy Variation')
    plt.axhline(y=0.12, color='black', linestyle=':', label='Planck Cosmological Limit (0.12 eV)')

    plt.title('Neutrino Absolute Mass Forecast in SPHY Formalism (Lambda_phi_alpha ~ 221.73)')
    plt.xlabel('Beam Propagation Energy E (GeV)')
    plt.ylabel('Effective Neutrino Mass m_nu (eV/c2)')
    plt.legend(loc='upper right')
    plt.grid(True, linestyle='--', alpha=0.5)

    output_plot = "sphy_mass_calculation_from_parquet.png"
    plt.tight_layout()
    plt.savefig(output_plot, dpi=300)
    print(f"[*] Plot saved successfully as: {output_plot}")
    
    print("[*] Opening interactive Matplotlib viewer...")
    plt.show() # Abre a janela gráfica interativa do Matplotlib

if __name__ == "__main__":
    main()